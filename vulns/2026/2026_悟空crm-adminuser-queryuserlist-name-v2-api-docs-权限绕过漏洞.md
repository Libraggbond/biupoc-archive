---
title: 悟空CRM /adminUser/queryUserList///;name=/v2/api-docs 权限绕过漏洞
cve: ''
severity: 严重
type: 权限绕过
vendor: ''
product: 悟空CRM
published: '2026-01-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/HUk0asqYfsG9aesg9sj7qnDX2sAGiawR1Z0NFxWaKT2N7kd8tycuKOyyaaDTjvc6MH2B5CPr-gXBND_XB8obR2z_M2froAbUjViLTTnsmgW00XD0rzOJ2MbiKiLTh6gyZGU
references:
- https://github.com/SourByte05/SourByte-Lab/issues/8
- https://www.gm7.org/archives/47027
- http://152.67.113.27/articles/%E6%9C%80%E6%96%B0POC%E6%B1%87%E6%80%BB+%E2%80%94+2026%E5%B9%B44%E6%9C%88%E5%A4%9A%E4%BA%A7%E5%93%81%E5%A4%9A%E7%B1%BB%E5%9E%8B%E9%80%9F%E9%80%92%E4%B8%8E%E5%BA%94%E6%80%A5%E5%BB%BA%E8%AE%AE_14079896_csdn.html
---

# 悟空CRM /adminUser/queryUserList///;name=/v2/api-docs 权限绕过漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/HUk0asqYfsG9aesg9sj7qnDX2sAGiawR1Z0NFxWaKT2N7kd8tycuKOyyaaDTjvc6MH2B5CPr-gXBND_XB8obR2z_M2froAbUjViLTTnsmgW00XD0rzOJ2MbiKiLTh6gyZGU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：权限绕过
- **影响产品**：悟空CRM
- **收录日期**：2026-01-30
- **PoC 状态**：Not yet public

## 描述

悟空 CRM 系统中，/adminUser/queryUserList 接口存在权限绕过漏洞。由于接口路径未进行严格的规范化和权限校验，攻击者可通过构造特殊路径（如使用多余斜杠及分号参数注入 ///;name=/v2/api-docs），绕过原有的访问控制机制，在未授权的情况下成功访问受限接口并获取系统用户数据。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/SourByte05/SourByte-Lab/issues/8
- https://www.gm7.org/archives/47027
- http://152.67.113.27/articles/%E6%9C%80%E6%96%B0POC%E6%B1%87%E6%80%BB+%E2%80%94+2026%E5%B9%B44%E6%9C%88%E5%A4%9A%E4%BA%A7%E5%93%81%E5%A4%9A%E7%B1%BB%E5%9E%8B%E9%80%9F%E9%80%92%E4%B8%8E%E5%BA%94%E6%80%A5%E5%BB%BA%E8%AE%AE_14079896_csdn.html
