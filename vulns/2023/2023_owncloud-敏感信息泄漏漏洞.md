---
title: OwnCloud 敏感信息泄漏漏洞
cve: ''
severity: 高危
type: 其他
vendor: owncloud
product: OwnCloud
published: '2023-11-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/bNcRYzIufxD5Kk-ijFBeVUjxcVbDgxMY2l62QaBEqUn_7IvVOdHbsMgonQmdlQ5FO7NuEQkBYLY
references: []
---

# OwnCloud 敏感信息泄漏漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/bNcRYzIufxD5Kk-ijFBeVUjxcVbDgxMY2l62QaBEqUn_7IvVOdHbsMgonQmdlQ5FO7NuEQkBYLY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：其他
- **影响产品**：OwnCloud
- **收录日期**：2023-11-23
- **PoC 状态**：Not yet public

## 描述

ownCloud owncloud/graphapi 0.2.x在0.2.1之前和0.3.x在0.3.1之前存在漏洞。graphapi应用程序依赖于提供URL的第三方GetPhpInfo.php库。当访问此URL时，会显示PHP环境的配置详细信息（phpinfo）。此信息包括Web服务器的所有环境变量，包括敏感数据，如ownCloud管理员密码、邮件服务器凭据和许可证密钥。官方CVSS评分10。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
