"""B01-CLOUD-004-H3 のチェック内容。"""

import importlib.util
import os
import sys
from pathlib import Path

TARGET = Path(os.environ["UITHO_TARGET"])          # 学習者のファイルがあるフォルダ
WORKSPACE = Path(os.environ["UITHO_WORKSPACE"])    # 作業フォルダ（1-workspace）


def load(name):
    sys.path.insert(0, str(TARGET))
    try:
        spec = importlib.util.spec_from_file_location(name, TARGET / f"{name}.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module
    finally:
        sys.path.remove(str(TARGET))

import base64
import hashlib
import tempfile
import types


def make_folder(files):
    folder = Path(tempfile.mkdtemp())
    for name, text in files.items():
        path = folder / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    return folder


# ---- AWS（boto3）のまね ----
class FakeS3:
    def __init__(self, objects):
        self.objects = dict(objects)          # キー → bytes
        self.calls = []

    def get_paginator(self, name):
        assert name == "list_objects_v2", f"get_paginator には \"list_objects_v2\" を渡します（{name!r} でした）"
        s3 = self

        class Paginator:
            def paginate(self, Bucket):
                keys = sorted(s3.objects)
                for i in range(0, max(len(keys), 1), 2):     # 2件ずつ、複数ページに分けて返す
                    page = {"KeyCount": len(keys[i:i + 2])}
                    if keys[i:i + 2]:
                        page["Contents"] = [{"Key": k, "ETag": '"' + hashlib.md5(s3.objects[k]).hexdigest() + '"'} for k in keys[i:i + 2]]
                    yield page
        return Paginator()

    def upload_file(self, Filename, Bucket, Key):
        self.calls.append(("upload", Key))
        self.objects[Key] = Path(Filename).read_bytes()

    def delete_object(self, Bucket, Key):
        self.calls.append(("delete", Key))
        del self.objects[Key]


# ---- Google Cloud（google-cloud-storage）のまね ----
class FakeBucket:
    def __init__(self, objects):
        self.objects = dict(objects)
        self.calls = []

    def list_blobs(self):
        return [self.blob(k) for k in sorted(self.objects)]

    def blob(self, name):
        bucket = self

        class Blob:
            def __init__(self):
                self.name = name
                data = bucket.objects.get(name)
                self.md5_hash = base64.b64encode(hashlib.md5(data).digest()).decode() if data is not None else None

            def upload_from_filename(self, filename):
                bucket.calls.append(("upload", name))
                bucket.objects[name] = Path(filename).read_bytes()

            def delete(self):
                bucket.calls.append(("delete", name))
                del bucket.objects[name]
        return Blob()


def load_with_fakes(name):
    """boto3 や google.cloud.storage を、まねたものに差し替えて読み込む。"""
    fakes = {"boto3": types.ModuleType("boto3"), "google": types.ModuleType("google"),
             "google.cloud": types.ModuleType("google.cloud"), "google.cloud.storage": types.ModuleType("google.cloud.storage")}
    fakes["google"].cloud = fakes["google.cloud"]
    fakes["google.cloud"].storage = fakes["google.cloud.storage"]
    saved = {k: sys.modules.get(k) for k in fakes}
    sys.modules.update(fakes)
    try:
        return load(name)
    finally:
        for k, v in saved.items():
            if v is None:
                sys.modules.pop(k, None)
            else:
                sys.modules[k] = v


def providers():
    found = [n for n in ("aws_sync", "gcp_sync") if (TARGET / f"{n}.py").exists()]
    assert found, "aws_sync.py か gcp_sync.py（選んだクラウドの方）を作ってください"
    return found


def fake_for(name, objects):
    return FakeS3(objects) if name == "aws_sync" else FakeBucket(objects)


def call(mod, name, fake, *args, **kw):
    return getattr(mod, name)(fake, *args, **kw) if True else None


def test_1():
    """バケットの中身をMD5で一覧にする"""
    for name in providers():
        m = load_with_fakes(name)
        objects = {"a.txt": b"hello", "b.txt": b"x", "c/d.txt": b"y"}
        fake = fake_for(name, objects)
        inv = m.remote_inventory(fake, "bucket") if name == "aws_sync" else m.remote_inventory(fake)
        assert inv.get("a.txt") == "5d41402abc4b2a76b9719d911017c592", f"{name}：a.txt の MD5 が違います（{inv.get('a.txt')!r}）"
        assert set(inv) == set(objects), f"{name}：一覧のキーが違います：{sorted(inv)}（ページが複数あっても、すべて集めます）"


def test_2():
    """applyなしでは何も変えない"""
    for name in providers():
        m = load_with_fakes(name)
        folder = make_folder({"a.txt": "hello", "new.txt": "new"})
        fake = fake_for(name, {"a.txt": b"hello", "old.txt": b"old"})
        plan = m.sync(fake, "bucket", folder) if name == "aws_sync" else m.sync(fake, folder)
        assert plan["upload"] == ["new.txt"] and plan["delete"] == ["old.txt"], f"{name}：計画が違います：{plan}"
        assert fake.calls == [], f"{name}：apply なしなのに、バケットを変えています：{fake.calls}"


def test_3():
    """applyでバケットが手元と同じになる"""
    for name in providers():
        m = load_with_fakes(name)
        folder = make_folder({"a.txt": "hello", "b.txt": "changed", "sub/c.txt": "new"})
        fake = fake_for(name, {"a.txt": b"hello", "b.txt": b"old", "gone.txt": b"bye"})
        if name == "aws_sync":
            m.sync(fake, "bucket", folder, apply=True)
            again = m.sync(fake, "bucket", folder)
        else:
            m.sync(fake, folder, apply=True)
            again = m.sync(fake, folder)
        assert fake.objects == {"a.txt": b"hello", "b.txt": "changed".encode(), "sub/c.txt": b"new"}, f"{name}：同期後のバケットが違います：{sorted(fake.objects)}"
        assert ("upload", "a.txt") not in fake.calls, f"{name}：変わっていない a.txt までアップロードしています"
        assert again["upload"] == [] and again["delete"] == [], f"{name}：2回目の同期で、まだ差分があります：{again}"
