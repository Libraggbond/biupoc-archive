---
title: 畅捷通T+ /tplus/ajaxpro/Ufida.T.SM.UIP.MultiCompanyController.Ufida.T.SM.UIP.ashx SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,两高一弱
vendor: 用友
product: 畅捷通
published: '2024-08-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/XlPeepWEPvNlljWWwWQhg1xEZa6IflaGKYuOayzlXMfZp84wKTezLA3CDHzYyGQZC34wOzjTX76dyf57vWeUOBbm_tCIQYgqzfcQvvcAP5qxtrU_eG4U6EJDrNrK_dumn4GHCCnx_P9ucS7dBNCWOj5Q
references: []
---

# 畅捷通T+ /tplus/ajaxpro/Ufida.T.SM.UIP.MultiCompanyController.Ufida.T.SM.UIP.ashx SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/XlPeepWEPvNlljWWwWQhg1xEZa6IflaGKYuOayzlXMfZp84wKTezLA3CDHzYyGQZC34wOzjTX76dyf57vWeUOBbm_tCIQYgqzfcQvvcAP5qxtrU_eG4U6EJDrNrK_dumn4GHCCnx_P9ucS7dBNCWOj5Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,两高一弱
- **影响产品**：畅捷通
- **收录日期**：2024-08-16
- **PoC 状态**：Not yet public

## 描述

畅捷通 T+ 是一款基于互联网的新型企业管理软件，功能模块包括：财务管理、采购管理、库存管理等。主要针对中小型工贸和商贸企业的财务业务一体化应用，融入了社交化、移动化、物联网、电子商务、互联网信息订阅等元素。其Ufida.T.SM.UIP.MultiCompanyController,Ufida.T.SM.UIP.ashx接口没有对外部输入的SQL语句进行严格的校验和过滤，直接带入数据库执行，导致未经身份验证的远程攻击者可以利用SQL注入漏洞获取数据库中的信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
