---
title: 用友畅捷通 /tplus/UFAQD/keyEdit.aspx 文件 KeyID 参数 SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: 用友
product: 用友畅捷通
published: '2024-05-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/sxQ9aIK_7mxj8otPkFS6jOEOC6BtfyiZ6jXRwkGahik938osoNHASGTFZn1xwKBx_v5ClN4v7ix1CsdPbBbVL8NmqFeQPZTMSk5hInitB9UuH7J2HrBBSlo3QmS1UrbiblZqiMjHhsIU
references:
- https://gobysec.net/updates#yongyou
---

# 用友畅捷通 /tplus/UFAQD/keyEdit.aspx 文件 KeyID 参数 SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/sxQ9aIK_7mxj8otPkFS6jOEOC6BtfyiZ6jXRwkGahik938osoNHASGTFZn1xwKBx_v5ClN4v7ix1CsdPbBbVL8NmqFeQPZTMSk5hInitB9UuH7J2HrBBSlo3QmS1UrbiblZqiMjHhsIU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：用友畅捷通
- **收录日期**：2024-05-24
- **PoC 状态**：Not yet public

## 描述

畅捷通 T+ 是一款灵动，智慧，时尚的基于互联网时代开发的管理软件，主要针对中小型工贸与商贸企业，尤其适合有异地多组织机构（多工厂，多仓库，多办事处，多经销商）的企业，涵盖了财务，业务，生产等领域的应用畅捷通keyEdit接口处存在SQL注入漏洞，攻击者未经授权可以访问数据库中的数据，从而盗取用户数据，造成用户信息泄露

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#yongyou
