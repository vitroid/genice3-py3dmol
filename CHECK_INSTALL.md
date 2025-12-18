# genice3-py3dmol インストール確認手順

## 1. インストール方法

### 開発モードでインストール（推奨）

```bash
cd /Users/matto/Dropbox/gitbox/genice3-py3dmol
pip install -e .
```

または、仮想環境を使用する場合：

```bash
cd /Users/matto/Dropbox/gitbox/genice3-py3dmol
python3 -m venv venv
source venv/bin/activate
pip install -e .
```

## 2. インストール確認

以下のコマンドで entry point が登録されているか確認：

```bash
python3 -c "from importlib.metadata import entry_points; eps = entry_points(group='genice3_exporter'); print('Found entry points:'); [print(f'  {ep.name} -> {ep.value}') for ep in eps]"
```

`py3dmol` が表示されれば成功です。

## 3. GenIce3 からの確認

```bash
cd /Users/matto/Dropbox/gitbox/GenIce2
python3 test_py3dmol_plugin.py
```

すべてのチェックが ✓ になれば成功です。

## 4. 動作確認

```python
from genice3.plugin import UnitCell, Exporter
from genice3.genice import GenIce3

genice = GenIce3(unitcell=UnitCell("ice1h_unit"))
view = Exporter("py3dmol").get_view(genice)
view.show()
```

## トラブルシューティング

### entry point が見つからない場合

1. インストールが完了しているか確認：

   ```bash
   pip show genice3-py3dmol
   ```

2. `pyproject.toml`の entry point 設定を確認：

   ```toml
   [tool.poetry.plugins.genice3_exporter]
   py3dmol = "genice3_py3dmol.exporter.py3dmol"
   ```

3. 再インストール：
   ```bash
   pip uninstall genice3-py3dmol
   pip install -e .
   ```

### モジュールが見つからない場合

1. Python のパスを確認：

   ```python
   import sys
   print(sys.path)
   ```

2. 仮想環境が有効になっているか確認：
   ```bash
   which python3
   ```

