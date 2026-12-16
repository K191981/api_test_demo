# JSONPlaceholder 接口自动化测试

## 项目简介
基于 Pytest + Requests 的接口自动化测试项目，针对公开 API（JSONPlaceholder）进行测试，共覆盖 5 条用例。

## 技术栈
- Python 3.14
- pytest
- requests

## 项目结构
- `conftest.py`：使用 fixture 管理 `base_url`
- `test_posts.py`：接口测试用例（含参数化）
- `requirements.txt`：依赖清单

## 如何运行
1. 安装依赖：`pip install -r requirements.txt`
2. 运行测试：`python -m pytest -v`（若已配置 PATH，也可直接 `pytest -v`）

## 测试内容
- 获取帖子列表（GET /posts）
- 获取单条帖子（GET /posts/{id}，`@pytest.mark.parametrize` 参数化 1/2/3）
- 创建帖子（POST /posts）

## 运行结果
5 passed