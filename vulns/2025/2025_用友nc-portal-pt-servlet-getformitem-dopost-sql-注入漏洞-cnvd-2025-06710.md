---
title: 用友NC /portal/pt/servlet/getFormItem/doPost SQL 注入漏洞 （CNVD-2025-06710）
cve: ''
severity: 严重
type: SQL注入,HW-2025,AI
vendor: 用友
product: 用友NC
published: '2025-07-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/SURQTOx2APkAnIedu0Kzo70Uu5eu0asWf9zs0CYFIEwPjQ4pElBr3QD5vWIsgEyMaDHps89VNaSz1KRqrSWfmEBwd1ZbSjp_f4NSTirQ1ZZIE5VhuggBc_pp-RDpjRBm9CGzgXgSrkENA5Lq6fOzpg
references:
- https://nosec.org/m/share/5892.html
- https://cn-sec.com/archives/4233858.html
- https://cn-sec.com/archives/tag/cnvd-2025-06710
- https://www.gm7.org/archives/32778
- https://bdziyi.com/66163/
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://cn-sec.com/archives/4233790.html
---

# 用友NC /portal/pt/servlet/getFormItem/doPost SQL 注入漏洞 （CNVD-2025-06710）

> 数据来源：[BiuPoC](https://poc.biu.life/ti/SURQTOx2APkAnIedu0Kzo70Uu5eu0asWf9zs0CYFIEwPjQ4pElBr3QD5vWIsgEyMaDHps89VNaSz1KRqrSWfmEBwd1ZbSjp_f4NSTirQ1ZZIE5VhuggBc_pp-RDpjRBm9CGzgXgSrkENA5Lq6fOzpg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入,HW-2025,AI
- **影响产品**：用友NC
- **收录日期**：2025-07-09
- **PoC 状态**：Not yet public

## 描述

用友NC是一款面向企业的综合管理软件，提供财务管理、供应链管理、人力资源管理等功能。用友NC的 /portal/pt/servlet/getFormItem/doPost 接口存在SQL注入漏洞，攻击者可以通过构造恶意SQL语句，未经授权访问数据库，获取敏感信息或对数据库进行破坏操作。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nosec.org/m/share/5892.html
- https://cn-sec.com/archives/4233858.html
- https://cn-sec.com/archives/tag/cnvd-2025-06710
- https://www.gm7.org/archives/32778
- https://bdziyi.com/66163/
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://cn-sec.com/archives/4233790.html
