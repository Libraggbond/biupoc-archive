---
title: 宏脉医美行业管理系统 /hmcConfig.json 信息泄露漏洞
cve: ''
severity: 高危
type: 信息泄露
vendor: ''
product: 宏脉医美行业管理系统
published: '2026-03-27'
poc: Public
language: http
source: https://gobysec.net/updates#
biupoc_url: https://poc.biu.life/ti/yScEjpuv5n5yiPc12hm5DIu-wWjyeidz7L4qjBvtpyQtLa6cKp9EhJhHjBhxSIijxvKiz8ows0gEy2D0wR6eLpQid2XU5lBpVgzGSFMwq5WQIyNGyuqRk_Fw29k
references:
- https://security.zone.ci/secarticles/wx/502683.html
- https://www.gm7.org/archives/47016
- https://github.com/tanjiti/sec_profile/blob/main/README_2026.md
- https://github.com/tanjiti/sec_profile/blob/main/README_202603.md
- https://security.zone.ci/e/tags/?tagname=hmcconfig.json
- https://www.gm7.org/archives/tag/%E6%BC%8F%E6%B4%9E%E9%A2%84%E8%AD%A6/page/307
- https://www.gm7.org/archives/58036
- https://stemcellsclinical.com/vulnerability?page=2
---

# 宏脉医美行业管理系统 /hmcConfig.json 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/yScEjpuv5n5yiPc12hm5DIu-wWjyeidz7L4qjBvtpyQtLa6cKp9EhJhHjBhxSIijxvKiz8ows0gEy2D0wR6eLpQid2XU5lBpVgzGSFMwq5WQIyNGyuqRk_Fw29k) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：信息泄露
- **影响产品**：宏脉医美行业管理系统
- **收录日期**：2026-03-27
- **PoC 状态**：Public

## 描述

宏脉医美行业管理系统存在敏感信息泄露漏洞。系统在Web根目录下存放了名为 hmcConfig.json 的配置文件，且未对该文件设置合理的访问控制权限。攻击者可以通过构造特定的URL请求直接下载或读取该文件。该配置文件通常包含数据库连接信息、系统运行参数、第三方API接口凭证或其他关键业务配置，一旦泄露，攻击者可利用这些信息进一步实施数据库攻击、接管系统权限或窃取医美机构的客户敏感数据。

## PoC

```http
GET /hmcConfig.json HTTP/1.1
```

独立文件：[`pocs/2026/2026_宏脉医美行业管理系统-hmcconfig-json-信息泄露漏洞.http`](../../pocs/2026/2026_宏脉医美行业管理系统-hmcconfig-json-信息泄露漏洞.http)


## 参考链接

- 来源：https://gobysec.net/updates#
- https://security.zone.ci/secarticles/wx/502683.html
- https://www.gm7.org/archives/47016
- https://github.com/tanjiti/sec_profile/blob/main/README_2026.md
- https://github.com/tanjiti/sec_profile/blob/main/README_202603.md
- https://security.zone.ci/e/tags/?tagname=hmcconfig.json
- https://www.gm7.org/archives/tag/%E6%BC%8F%E6%B4%9E%E9%A2%84%E8%AD%A6/page/307
- https://www.gm7.org/archives/58036
- https://stemcellsclinical.com/vulnerability?page=2
