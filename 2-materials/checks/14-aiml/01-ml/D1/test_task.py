"""B01-AIML-001-D1 のチェック内容（データから学ぶ仕組みを作ろうの構成図）。

ここで確かめるのは、図の骨組み（だれが、何を通って、どこにつながるか）だけです。
何を確かめるかは spec.yml に書いてあります。足りない部品や置き方は、Claude のレビューで確かめます。
"""

from diagram import Spec

spec = Spec(__file__)


def test_1():
    """図形と矢印を読める"""
    spec.readable()


def test_2():
    """必要な部品がある"""
    spec.parts()


def test_3():
    """つながりがある"""
    spec.links()


def test_4():
    """つないではいけないところ"""
    spec.never()


def test_5():
    """流れに合う"""
    spec.fits()
