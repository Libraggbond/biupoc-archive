---
title: 孚盟云系统 /PagePopWindow/lkpClientsCust.aspx SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: 孚盟云
product: 孚盟云系统
published: '2025-12-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/hQ3_puotFz66rvbh0yuz42i05zOPYmSA-wSNxSUspvKIQQ7V6-pbCBwx8ma4xM7h8FeKCl5flBxU3VMk0l3-OlQDPWH-vaCk3U_0H97ISHRPPribdlz3D0YSPfz8sg
references:
- https://mrxn.net/jswz/fumacrm-PagePopWindow-lkpClientsCust-sqli.html
- https://www.gm7.org/archives/37538
- https://www.ddpoc.com/DVB-2026-10614.html
- https://security.zone.ci/e/tags/?tagname=lkpclientscust.aspx
- https://mrxn.net/record/202601
---

# 孚盟云系统 /PagePopWindow/lkpClientsCust.aspx SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/hQ3_puotFz66rvbh0yuz42i05zOPYmSA-wSNxSUspvKIQQ7V6-pbCBwx8ma4xM7h8FeKCl5flBxU3VMk0l3-OlQDPWH-vaCk3U_0H97ISHRPPribdlz3D0YSPfz8sg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：孚盟云系统
- **收录日期**：2025-12-19
- **PoC 状态**：Not yet public

## 描述

孚盟云系统是上海孚盟软件有限公司推出的企业管理类云平台，该漏洞存在于 /PagePopWindow/lkpClientsCust.aspx 文件中，攻击者可通过构造恶意的FilterSQL参数注入SQL语句，触发数据库类型转换错误并获取数据库敏感信息，或执行任意SQL命令，可能导致数据泄露、篡改等严重后果。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/fumacrm-PagePopWindow-lkpClientsCust-sqli.html
- https://www.gm7.org/archives/37538
- https://www.ddpoc.com/DVB-2026-10614.html
- https://security.zone.ci/e/tags/?tagname=lkpclientscust.aspx
- https://mrxn.net/record/202601
