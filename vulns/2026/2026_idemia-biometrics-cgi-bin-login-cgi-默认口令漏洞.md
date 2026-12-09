---
title: IDEMIA BIOMetrics /cgi-bin/login.cgi 默认口令漏洞
cve: ''
severity: 中危
type: 默认口令
vendor: ''
product: IDEMIA BIOMetrics
published: '2026-03-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/LkyjrSsQSZBIBPzVBXo1TgZQEIn9kSxyCde--q7IrM_Vhupw8qX6USVAMw4fbzQq78G33ugf9l8_szTlGO5LjHeS_njCLWjc76i5yx0WJg
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/default-logins/idemia/idemia-biometrics-default-login.yaml
- https://github.com/projectdiscovery/nuclei-templates/issues/1819
- https://github.com/projectdiscovery/nuclei-templates/issues/10126
- https://s4e.io/tools/idemia-biometrics-default-login-scanner
- https://stemcellsclinical.com/vulnerability?page=3
---

# IDEMIA BIOMetrics /cgi-bin/login.cgi 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/LkyjrSsQSZBIBPzVBXo1TgZQEIn9kSxyCde--q7IrM_Vhupw8qX6USVAMw4fbzQq78G33ugf9l8_szTlGO5LjHeS_njCLWjc76i5yx0WJg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：默认口令
- **影响产品**：IDEMIA BIOMetrics
- **收录日期**：2026-03-09
- **PoC 状态**：Not yet public

## 描述

IDEMIA是全球增强身份识别领域的领导者，其生物识别技术处于行业顶尖水平，通过人脸、指纹、虹膜等技术，提供安全、精准的身份验证解决方案。IDEMIA BIOMetrics存在默认管理账户密码12345。攻击者可通过默认口令漏洞控制整个平台，使用管理员权限操作核心的功能。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/default-logins/idemia/idemia-biometrics-default-login.yaml
- https://github.com/projectdiscovery/nuclei-templates/issues/1819
- https://github.com/projectdiscovery/nuclei-templates/issues/10126
- https://s4e.io/tools/idemia-biometrics-default-login-scanner
- https://stemcellsclinical.com/vulnerability?page=3
