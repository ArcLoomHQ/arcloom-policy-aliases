# arcloom-policy-aliases

`policy-aliases` 将 `refund` 和 `parcel` 先转换成关键词，为 `policy.search@1` 提供同一调用约定。只选择一个提供者。

## 安装和验证

Python 3.9+。在当前仓库根目录运行。下列命令假设依赖仓库已按原名检出到同级目录。

```shell
python -m pip install ../arcloom ../arcloom-policy-basic .
python -m unittest discover -s tests -v
```

[ArcLoom 核心](https://github.com/LittleBlacky/arcloom)
