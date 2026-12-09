---
title: 泛微E-Office /general/crm/record/detail.php SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入,两高一弱2025
vendor: 泛微
product: 泛微E-Office
published: '2025-08-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/6jwAKSF3L-LddO8a9iffHffkJiovLv9QnKHAm9P7EIOfpMK9dDplgyaUTkh37UuXZQoglJbst--LGG4KKpPKLXfRiYvMgDzWWt18KCIBJxFuK13fPNUs5Jk
references:
- https://github.com/ax1sX/SecurityList/blob/main/Other_OA/%E6%B3%9B%E5%BE%AEE-Office.md
- https://download.xray.cool/vul/453vul.pdf
- https://stack.chaitin.com/techblog/detail/180
- https://mrxn.net/jswz/eoffice-general-new_mytable-content_list-content-sqli.html
- http://www.aqtd.com/nd.jsp?fromColId=-1&id=6700&_ngc=-1
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11_v2
---

# 泛微E-Office /general/crm/record/detail.php SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/6jwAKSF3L-LddO8a9iffHffkJiovLv9QnKHAm9P7EIOfpMK9dDplgyaUTkh37UuXZQoglJbst--LGG4KKpPKLXfRiYvMgDzWWt18KCIBJxFuK13fPNUs5Jk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入,两高一弱2025
- **影响产品**：泛微E-Office
- **收录日期**：2025-08-22
- **PoC 状态**：Not yet public

## 描述

泛微E-Office 是一款广泛应用于企业的办公自动化系统。该漏洞存在于 /general/crm/record/detail.php 接口中，攻击者可以通过构造恶意的 SQL 查询语句，利用该漏洞获取数据库中的敏感信息，甚至可能导致数据库被完全控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/ax1sX/SecurityList/blob/main/Other_OA/%E6%B3%9B%E5%BE%AEE-Office.md
- https://download.xray.cool/vul/453vul.pdf
- https://stack.chaitin.com/techblog/detail/180
- https://mrxn.net/jswz/eoffice-general-new_mytable-content_list-content-sqli.html
- http://www.aqtd.com/nd.jsp?fromColId=-1&id=6700&_ngc=-1
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11_v2
