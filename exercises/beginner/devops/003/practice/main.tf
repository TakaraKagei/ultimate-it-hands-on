# 練習用のTerraformの設定ファイル
# クラウドではなく、自分のパソコンにファイルを1つ作るだけです

terraform {
  required_providers {
    local = {
      source  = "hashicorp/local"
      version = "~> 2.5"
    }
  }
}

variable "name" {
default = "あなた"
    type= string
}

resource "local_file" "greeting" {
  filename = "${path.module}/hello.txt"
  content  = "こんにちは、${var.name}さん\n"
}
