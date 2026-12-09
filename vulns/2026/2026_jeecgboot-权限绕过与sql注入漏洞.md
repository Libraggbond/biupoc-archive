---
title: JeecgBoot 权限绕过与SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: jeecg
product: JeecgBoot
published: '2026-08-18 17:28:19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/bBBrmMV2h_5npO2Tzx8hN_9acBWqbkQyXKdXJ59CcP8PyXLNFrg9ARDP42Ye29Py5oufF3S1XHvy9kh2GTIQ9AWYMQ
references:
- https://github.com/jeecgboot/JeecgBoot/issues/9677
- https://github.com/jeecgboot/JeecgBoot/issues/9434
- https://github.com/jeecgboot/JeecgBoot/issues/8335
- https://github.com/advisories/GHSA-gj8w-ffq9-6828
- https://github.com/jeecgboot/JeecgBoot/issues/9522
- https://github.com/jeecgboot/JeecgBoot/issues/9524
- https://github.com/jeecgboot/JeecgBoot/issues/9525
- https://github.com/jeecgboot/JeecgBoot/issues/9491
- https://cn-sec.com/archives/2040909.html
- https://cn-sec.com/archives/4280749.html
- https://cn-sec.com/archives/3866086.html
- https://cn-sec.com/archives/1637376.html
- https://xz.aliyun.com/news/91794
- https://r4gd0ll.github.io/2025/JEECGBOOT_BYPASS_SQLInject.html
- https://nvd.nist.gov/vuln/detail/CVE-2025-51825
---

# JeecgBoot 权限绕过与SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/bBBrmMV2h_5npO2Tzx8hN_9acBWqbkQyXKdXJ59CcP8PyXLNFrg9ARDP42Ye29Py5oufF3S1XHvy9kh2GTIQ9AWYMQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：JeecgBoot
- **收录日期**：2026-08-18 17:28:19
- **PoC 状态**：Not yet public

## 描述

JeecgBoot 存在权限绕过与SQL注入组合漏洞。攻击者可利用Shiro路由匹配差异，在API路径后附加特定后缀绕过JWT认证，以匿名身份访问敏感数据接口。随后利用参数过滤不完善的SQL注入点，通过布尔盲注窃取数据库信息，进一步利用该漏洞可能导致服务器沦陷。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/jeecgboot/JeecgBoot/issues/9677
- https://github.com/jeecgboot/JeecgBoot/issues/9434
- https://github.com/jeecgboot/JeecgBoot/issues/8335
- https://github.com/advisories/GHSA-gj8w-ffq9-6828
- https://github.com/jeecgboot/JeecgBoot/issues/9522
- https://github.com/jeecgboot/JeecgBoot/issues/9524
- https://github.com/jeecgboot/JeecgBoot/issues/9525
- https://github.com/jeecgboot/JeecgBoot/issues/9491
- https://cn-sec.com/archives/2040909.html
- https://cn-sec.com/archives/4280749.html
- https://cn-sec.com/archives/3866086.html
- https://cn-sec.com/archives/1637376.html
- https://xz.aliyun.com/news/91794
- https://r4gd0ll.github.io/2025/JEECGBOOT_BYPASS_SQLInject.html
- https://nvd.nist.gov/vuln/detail/CVE-2025-51825
