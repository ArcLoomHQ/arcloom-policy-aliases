# arcloom-policy-aliases

给政策查询增加同义词映射，使用与基础检索器相同的服务契约。

**Python 3.9+** · [版本 0.1.0](pyproject.toml) · [源码](src/) · [ArcLoom 内核](https://github.com/ArcLoomHQ/arcloom) · [Apache-2.0](LICENSE)

## 安装

在 [ArcLoomHQ](https://github.com/ArcLoomHQ) 下检出以下依赖仓库，与本仓库放在同一级目录。安装命令包含下方示例和测试所需的本地组件。

[arcloom](https://github.com/ArcLoomHQ/arcloom)、[arcloom-policy-basic](https://github.com/ArcLoomHQ/arcloom-policy-basic)

激活虚拟环境，在本仓库根目录执行。

```shell
python -m pip install ../arcloom ../arcloom-policy-basic .
```

## 快速开始

保持问题相同，仅替换检索函数。将以下代码保存到临时目录下的 `demo.py`，用当前环境执行 `python demo.py`。

```python
from arcloom_policy_aliases import alias_search
from arcloom_policy_basic import basic_search

print(basic_search("refund"), "returns#1" in alias_search("refund"))
```

预期输出

```text
None True
```

## 使用说明

`policy-aliases` 将 `refund` 和 `parcel` 先转换成关键词，为 `policy.search@1` 提供同一调用约定。只选择一个提供者。

## 测试与验证

在仓库根目录运行[测试用例](tests/)。

```shell
python -m unittest discover -s tests -v
```

上面的快速示例和回归测试不需要远程模型凭据。提交问题时请附上 Python 版本、最小输入和预期结果，并删去本地凭据与用户数据。

## 许可证

本项目采用 [Apache License 2.0](LICENSE)，SPDX 标识为 `Apache-2.0`。
