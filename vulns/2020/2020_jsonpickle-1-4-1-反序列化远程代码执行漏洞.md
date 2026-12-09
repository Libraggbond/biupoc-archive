---
title: Jsonpickle <=1.4.1 反序列化远程代码执行漏洞
cve: ''
severity: 严重
type: 逻辑漏洞
vendor: ''
product: JSON
published: '2020-12-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/3xWURwX832nlhsf_IoDjwpJATCB8zDz5rQI9aoOP9m_EMF0vC_FcDENyjOZKC3toC94DfLHf90wVMWs2g-9dzZ0LZ7qiLYsUI6VWWaz0b82zhA
references:
- https://nvd.nist.gov/vuln/detail/CVE-2020-22083
- https://zone.ci/aliyun/ali_nvd/105952.html
- https://github.com/jsonpickle/jsonpickle/issues/332
- https://www.sentinelone.com/vulnerability-database/cve-2020-22083/
- https://payatu.com/advisory/code-execution-json-pickle/
- https://versprite.com/blog/application-security/into-the-jar-jsonpickle-exploitation/
- https://sourcery.ai/vulnerabilities/python-jsonpickle-deserialization-rce
- https://github.com/pyupio/safety-db/issues/2368
---

# Jsonpickle <=1.4.1 反序列化远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3xWURwX832nlhsf_IoDjwpJATCB8zDz5rQI9aoOP9m_EMF0vC_FcDENyjOZKC3toC94DfLHf90wVMWs2g-9dzZ0LZ7qiLYsUI6VWWaz0b82zhA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：逻辑漏洞
- **影响产品**：JSON
- **收录日期**：2020-12-18
- **PoC 状态**：Not yet public

## 描述

jsonpickle through 1.4.1 存在安全漏洞，该漏洞允许通过decode()函数在恶意负载反序列化期间远程执行代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2020-22083
- https://zone.ci/aliyun/ali_nvd/105952.html
- https://github.com/jsonpickle/jsonpickle/issues/332
- https://www.sentinelone.com/vulnerability-database/cve-2020-22083/
- https://payatu.com/advisory/code-execution-json-pickle/
- https://versprite.com/blog/application-security/into-the-jar-jsonpickle-exploitation/
- https://sourcery.ai/vulnerabilities/python-jsonpickle-deserialization-rce
- https://github.com/pyupio/safety-db/issues/2368
