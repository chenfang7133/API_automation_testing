# JSON API 自动化测试框架设计文档

## 一、设计原则

### 1.1 数据驱动
- **核心理念**：测试数据与测试代码分离
- **实现方式**：使用 YAML/JSON 文件存储测试数据
- **优势**：
  - 便于维护和扩展测试用例
  - 非技术人员也能参与测试数据维护
  - 支持参数化测试，减少代码重复

### 1.2 分层架构
```
┌─────────────────────────────────────┐
│         测试用例层 (Testcases)       │  业务逻辑测试
├─────────────────────────────────────┤
│          API 对象层 (API)            │  接口封装
├─────────────────────────────────────┤
│          核心层 (Core)               │  HTTP 客户端
├─────────────────────────────────────┤
│          工具层 (Utils)              │  辅助工具
├─────────────────────────────────────┤
│          配置层 (Config)             │  环境配置
└─────────────────────────────────────┘
```

### 1.3 环境无关性
- 通过配置文件管理多环境配置
- 支持环境变量覆盖
- 一键切换测试环境

### 1.4 高内聚低耦合
- 每个模块职责单一
- 模块间依赖最小化
- 便于单元测试和重构

## 二、技术选型

### 2.1 核心技术栈

| 技术 | 版本 | 选型理由 |
|------|------|----------|
| Python | 3.11+ | 语法简洁、生态丰富、易于学习 |
| Pytest | 7.4+ | 功能强大、插件丰富、社区活跃 |
| Requests | 2.31+ | 简洁易用、支持会话管理 |
| Allure | 2.13+ | 美观的测试报告、支持历史趋势 |
| PyYAML | 6.0+ | 人类可读、便于维护 |
| Faker | 20.1+ | 生成各种测试数据 |
| Loguru | 0.7+ | 简洁的日志管理 |

### 2.2 选型对比

#### 测试框架选择
- **Pytest vs Unittest**：Pytest 提供更简洁的语法、更强大的 fixture 机制
- **Pytest vs Robot Framework**：Pytest 更适合代码驱动的测试，RF 更适合关键字驱动

#### HTTP 客户端选择
- **Requests vs HTTPX**：Requests 更成熟稳定，HTTPX 支持异步但学习成本高
- **Requests vs Urllib**：Requests API 更简洁，功能更丰富

#### 报告工具选择
- **Allure vs HTML**：Allure 提供更丰富的功能（历史趋势、失败截图、环境信息）
- **Allure vs ReportPortal**：Allure 更轻量，ReportPortal 功能更强大但部署复杂

## 三、核心模块设计

### 3.1 HTTP 客户端封装 (core/http_client.py)

**设计目标**：
- 统一 HTTP 请求接口
- 自动处理重试机制
- 统一日志记录
- 支持 Token 认证

**核心功能**：
```python
class HttpClient:
    - request()      # 通用请求方法
    - get()          # GET 请求
    - post()         # POST 请求
    - put()          # PUT 请求
    - delete()       # DELETE 请求
    - patch()        # PATCH 请求
    - set_token()    # 设置认证 Token
    - clear_token()  # 清除认证 Token
```

**重试策略**：
- 总重试次数：3 次
- 重试状态码：429, 500, 502, 503, 504
- 退避策略：指数退避

### 3.2 API 对象层 (api/)

**设计模式**：模板方法模式

**基类设计** (base_api.py)：
```python
class BaseAPI:
    - login()              # 登录获取 Token（子类实现）
    - set_token()          # 设置 Token
    - _handle_response()   # 统一响应处理
```

**子类设计**：
- UserAPI：用户相关接口
- ProductAPI：产品相关接口
- 可扩展：OrderAPI、PaymentAPI 等

### 3.3 数据驱动模块 (utils/data_loader.py)

**支持格式**：
- YAML 文件
- JSON 文件

**数据结构**：
```yaml
test_module:
  - case_id: "TEST_001"
    case_name: "测试用例名称"
    input_data: {...}
    expected_result: {...}
    is_valid: true
```

### 3.4 响应验证模块 (utils/validator.py)

**验证功能**：
- HTTP 状态码验证
- 业务响应码验证
- JSON Schema 验证
- 字段值验证
- 字段类型验证
- 响应结构验证

### 3.5 测试数据生成 (utils/faker_utils.py)

**生成类型**：
- 用户数据：用户名、邮箱、手机号、密码
- 产品数据：名称、描述、价格、库存
- 通用数据：日期、数字、文本、URL

## 四、难点解决方案

### 4.1 鉴权 (Token) 管理

**问题**：多个接口需要认证，Token 可能过期

**解决方案**：
1. 使用 Fixture 管理 Token 生命周期
2. 在 BaseAPI 中统一设置 Token
3. 实现 Token 自动刷新机制

```python
@pytest.fixture
def auth_token(user_api):
    token = user_api.login(username, password)
    return token

@pytest.fixture
def authenticated_api(user_api, auth_token):
    user_api.set_token(auth_token)
    return user_api
```

### 4.2 接口依赖处理

**问题**：某些接口需要前置接口的数据

**解决方案**：
1. 使用 Fixture 管理依赖关系
2. 实现 setup/teardown 机制
3. 自动清理测试数据

```python
@pytest.fixture
def created_product(auth_api):
    product = auth_api.create_product(data)
    yield product
    auth_api.delete_product(product.id)  # 清理
```

### 4.3 JSON Schema 校验

**问题**：需要验证响应数据的结构

**解决方案**：
1. 定义 JSON Schema 文件
2. 使用 jsonschema 库进行验证
3. 集成到测试用例中

```python
schema = {
    "type": "object",
    "properties": {
        "code": {"type": "integer"},
        "message": {"type": "string"},
        "data": {"type": "object"}
    }
}
ResponseValidator.validate_json_schema(response_data, schema)
```

### 4.4 环境切换

**问题**：需要在不同环境运行测试

**解决方案**：
1. 配置文件管理多环境配置
2. 环境变量覆盖
3. 命令行参数指定

```yaml
environments:
  dev:
    base_url: "https://dev-api.example.com"
  test:
    base_url: "https://test-api.example.com"
```

```bash
export TEST_ENV=test
pytest
```

## 五、CI/CD 集成

### 5.1 GitLab CI

**流水线阶段**：
1. install：安装依赖
2. test：运行测试（冒烟/回归/完整）
3. report：生成测试报告
4. notify：发送通知

**触发条件**：
- Push 到 main/develop 分支
- Merge Request
- 定时任务

### 5.2 Jenkins

**Pipeline 特性**：
- 参数化构建
- 多环境选择
- 测试类型选择
- 自动发布报告

### 5.3 GitHub Actions

**工作流**：
- Push/PR 触发
- 定时执行
- 自动部署报告到 GitHub Pages

## 六、最佳实践

### 6.1 测试用例编写

1. **命名规范**：使用描述性的测试名称
2. **使用 Allure 标注**：添加 feature、story、title
3. **合理使用标记**：smoke、regression、critical
4. **异常处理**：捕获并记录异常
5. **日志记录**：关键步骤添加日志

### 6.2 数据管理

1. **数据驱动优先**：避免硬编码测试数据
2. **使用 Faker**：生成随机测试数据
3. **数据隔离**：每个测试用例使用独立数据
4. **数据清理**：测试结束后清理测试数据

### 6.3 代码质量

1. **遵循 PEP 8**：代码风格统一
2. **添加注释**：关键逻辑添加注释
3. **类型提示**：使用类型注解
4. **单元测试**：对工具类编写单元测试

### 6.4 性能优化

1. **并发执行**：使用 pytest-xdist
2. **请求复用**：使用 Session 复用连接
3. **数据缓存**：缓存常用数据
4. **选择性执行**：使用标记执行特定测试

## 七、扩展性设计

### 7.1 添加新的 API

1. 在 `api/` 目录创建新的 API 类
2. 继承 `BaseAPI` 基类
3. 实现具体的接口方法
4. 编写对应的测试用例

### 7.2 添加新的验证器

1. 在 `utils/validator.py` 添加新的验证方法
2. 遵循现有命名规范
3. 添加详细的文档字符串

### 7.3 集成新的报告工具

1. 在 `pytest.ini` 添加报告插件配置
2. 在 CI/CD 配置中添加报告生成步骤
3. 更新文档说明

## 八、安全考虑

1. **敏感信息保护**：
   - 使用环境变量存储敏感信息
   - 不将 .env 文件提交到版本控制
   - Token 不记录到日志

2. **数据隔离**：
   - 使用独立的测试数据库
   - 测试数据与生产数据隔离
   - 测试结束后清理数据

3. **访问控制**：
   - 测试环境使用独立账号
   - 限制测试账号权限
   - 定期更换测试账号密码

## 九、监控与告警

1. **测试结果监控**：
   - CI/CD 流水线状态
   - 测试通过率趋势
   - 失败用例统计

2. **告警机制**：
   - 测试失败发送通知
   - 关键测试失败立即告警
   - 集成钉钉、企业微信、邮件

## 十、持续改进

1. **定期回顾**：
   - 每周回顾测试用例覆盖率
   - 每月回顾框架性能
   - 每季度回顾技术栈更新

2. **优化方向**：
   - 提高测试执行效率
   - 增强报告可视化
   - 优化测试数据管理
   - 引入 AI 辅助测试

---

**文档版本**：v1.0.0  
**最后更新**：2024-02-28  
**维护团队**：API 测试框架开发团队
