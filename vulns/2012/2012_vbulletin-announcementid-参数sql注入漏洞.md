---
title: VBulletin ‘announcementid’ 参数SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: vbulletin
product: vBulletin
published: '2012-08-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/oTjunVhlhRhfO3XVSvCDKCmU0_k8sA3WNKnITH3tHH5jt1Vw8q304aI_vHifnhiJYUcASs1tgmYvqu955S4hnPUlm7I_mDrWzeuUJZ_ADQ
references: []
---

# VBulletin ‘announcementid’ 参数SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/oTjunVhlhRhfO3XVSvCDKCmU0_k8sA3WNKnITH3tHH5jt1Vw8q304aI_vHifnhiJYUcASs1tgmYvqu955S4hnPUlm7I_mDrWzeuUJZ_ADQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：vBulletin
- **收录日期**：2012-08-29
- **PoC 状态**：Not yet public

## 描述

vBulletin是美国Internet Brands和vBulletin Solutions公司共同开发的一款开源的商业Web论坛程序。 VBulletin中的announcement.php中存在SQL注入漏洞，该漏洞源于对用户提供的数据在用于SQL查询之前未经充分过滤。攻击者可利用该漏洞操控应用程序，访问或修改数据，或在底层数据库中利用该漏洞。VBulletin 4.1.10版本中存在该漏洞，其他版本也可能受到影响。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
