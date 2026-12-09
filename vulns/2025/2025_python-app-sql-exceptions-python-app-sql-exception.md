---
title: 'python-app-sql-exceptions: Python App - SQL Exception'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Python App
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/file/logs/python-app-sql-exceptions.yaml
biupoc_url: https://poc.biu.life/ti/TCZBWChloNYHUsuagC6iwNeT8qRv-KXJsNNLUNNMgk0rrI5vuGGnqnmrJO4JTziZwRM_urrsbqF1Ziw8cXavxHxH-A
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/file/logs/python-app-sql-exceptions.yaml
- https://projectdiscovery.io/blog/ultimate-nuclei-guide
- https://detection.fyi/sigmahq/sigma/application/python/app_python_sql_exceptions/
- https://0xleebai.medium.com/web-app-pentest-with-nuclei-b0234216cb18
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v8.6.2
- https://stackoverflow.com/questions/30996401/error-handling-in-python-mysql
- https://docs.python.org/3/tutorial/errors.html
- https://dev.mysql.com/doc/connector-python/en/connector-python-api-errors-error.html
- https://www.geeksforgeeks.org/python/python-exception-handling/
- https://dba.stackexchange.com/questions/294793/sql-connection-error-in-python-webapp-pandas-io-sql-databaseerror-execution-f
---

# python-app-sql-exceptions: Python App - SQL Exception

> 数据来源：[BiuPoC](https://poc.biu.life/ti/TCZBWChloNYHUsuagC6iwNeT8qRv-KXJsNNLUNNMgk0rrI5vuGGnqnmrJO4JTziZwRM_urrsbqF1Ziw8cXavxHxH-A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Python App
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

A generic SQL exception was discovered in Python according to PEP 249.

## PoC

```yaml
id: python-app-sql-exceptions

info:
  name: Python App - SQL Exception
  author: geeknik
  severity: medium
  description: A generic SQL exception was discovered in Python according to PEP 249.
  reference:
    - https://www.python.org/dev
    - https://peps.python.org/pep-0249/
  tags: file,logs,python,sql
file:
  - extensions:
      - all

    extractors:
      - type: regex
        name: exception
        part: body
        regex:
          - 'DataError'
          - 'IntegrityError'
          - 'ProgrammingError'
          - 'OperationalError'
# digest: 4a0a00473045022100a4a2bbec830dafa490dc85d7af2c22c1ce0571d4b74d83202ff43b825f21b2410220085929cc223ba2985fbe0e0ee276be67667be854a4f37202a602bbb0ed3cba65:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_python-app-sql-exceptions-python-app-sql-exception.yaml`](../../pocs/2025/2025_python-app-sql-exceptions-python-app-sql-exception.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/file/logs/python-app-sql-exceptions.yaml
- https://projectdiscovery.io/blog/ultimate-nuclei-guide
- https://detection.fyi/sigmahq/sigma/application/python/app_python_sql_exceptions/
- https://0xleebai.medium.com/web-app-pentest-with-nuclei-b0234216cb18
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v8.6.2
- https://stackoverflow.com/questions/30996401/error-handling-in-python-mysql
- https://docs.python.org/3/tutorial/errors.html
- https://dev.mysql.com/doc/connector-python/en/connector-python-api-errors-error.html
- https://www.geeksforgeeks.org/python/python-exception-handling/
- https://dba.stackexchange.com/questions/294793/sql-connection-error-in-python-webapp-pandas-io-sql-databaseerror-execution-f
