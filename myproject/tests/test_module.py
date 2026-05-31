# tests/test_module.py
#
# このファイルに pytest のテストを記述します。
# 以下のテスト手法を試してみましょう:
#
#   1. 基本アサーション         - assert で戻り値・型・リスト内容を検証
#   2. 例外テスト               - pytest.raises で送出される例外を検証
#   3. パラメータ化             - @pytest.mark.parametrize で複数ケースを一括実行
#   4. フィクスチャ             - @pytest.fixture で共通セットアップを定義
#   5. モック                   - monkeypatch / unittest.mock で外部依存を差し替え
#   6. 標準出力キャプチャ       - capsys.readouterr() で print 出力を検証
#   7. 一時ファイル             - tmp_path でテスト用ファイルを作成・検証
#   8. 警告キャプチャ           - pytest.warns で warnings.warn を検証
#   9. カスタムマーク           - @pytest.mark.slow / integration でテストを分類
#  10. 浮動小数点比較           - pytest.approx で誤差を許容した比較
#  11. クラスベーステスト       - class TestXxx: でテストをグループ化
#  12. スキップ                 - @pytest.mark.skip / skipif でテストを条件付きスキップ
