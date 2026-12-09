---
title: 天锐绿盾审批系统 /trwfe/login.jsp/.%2e/invoker/findCategoryPage.do SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入,盲注
vendor: 天锐绿盾
product: 天锐绿盾
published: '2025-11-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/JH3uXe5K-IQ8RMU1bDBhcmbDWbklHe7CcbwssbofPv3QJI0KNzaGUjIWxw7i3tf8gmfVnMQL4tuio_eeI0nsQybNfUKYSrn1T5g0F61obcT77XtvfnY5ykvPlJZ28jze8EuVr7EK04dLi_2vsCMi6bpPlCKm8Q
references:
- https://cn-sec.com/archives/4748039.html
- https://mrxn.net/jswz/trwfe-findCategoryPage-sqli.html
- https://cn-sec.com/archives/4721954.html
- https://www.gm7.org/archives/13418
- https://cn-sec.com/archives/tag/%E5%A4%A9%E9%94%90%E7%BB%BF%E7%9B%BE
---

# 天锐绿盾审批系统 /trwfe/login.jsp/.%2e/invoker/findCategoryPage.do SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/JH3uXe5K-IQ8RMU1bDBhcmbDWbklHe7CcbwssbofPv3QJI0KNzaGUjIWxw7i3tf8gmfVnMQL4tuio_eeI0nsQybNfUKYSrn1T5g0F61obcT77XtvfnY5ykvPlJZ28jze8EuVr7EK04dLi_2vsCMi6bpPlCKm8Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入,盲注
- **影响产品**：天锐绿盾
- **收录日期**：2025-11-28
- **PoC 状态**：Not yet public

## 描述

天锐绿盾审批系统的&nbsp;findCategoryPage.do&nbsp;接口存在SQL注入漏洞。攻击者可以通过构造恶意的SQL查询参数，直接操控数据库查询语句，从而绕过身份验证，获取未授权的数据、修改数据库内容或执行其他恶意操作。该漏洞可能导致敏感信息泄露，例如用户数据或系统配置信息，严重影响系统的数据完整性和机密性，进而降低整体系统安全性。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/4748039.html
- https://mrxn.net/jswz/trwfe-findCategoryPage-sqli.html
- https://cn-sec.com/archives/4721954.html
- https://www.gm7.org/archives/13418
- https://cn-sec.com/archives/tag/%E5%A4%A9%E9%94%90%E7%BB%BF%E7%9B%BE
