# インストール方法

## 開発モードでインストール

ローカルで開発する場合は、開発モードでインストールしてください：

```bash
cd /Users/matto/Dropbox/gitbox/genice3-py3dmol
pip install -e .
```

**重要**: entry point を登録するには、`pip install -e .`でインストールする必要があります。
単に PYTHONPATH に追加するだけでは、entry point は登録されません。

## 仮想環境を使用する場合

```bash
cd /Users/matto/Dropbox/gitbox/genice3-py3dmol
python3 -m venv venv
source venv/bin/activate
pip install -e .
```

## インストール確認

インストール後、以下のコマンドで確認できます：

```bash
python3 -c "from importlib.metadata import entry_points; eps = entry_points(group='genice3_exporter'); print('Found entry points:'); [print(f'  {ep.name} -> {ep.value}') for ep in eps]"
```

`py3dmol` が表示されれば成功です。

## 動作確認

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

2. 再インストール：

   ```bash
   pip uninstall genice3-py3dmol
   pip install -e .
   ```

3. 仮想環境が有効になっているか確認：
   ```bash
   which python3
   pip list | grep genice3-py3dmol
   ```

