---
title: 索贝融媒体 /sobey-mchEditor/mch/jztEditorScore/queryEditorScoreRank SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 索贝
product: 索贝融媒体
published: '2025-09-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/C0vV6YAItyjrtrI_Duz4Gyv3ymxqxFiXfROl_rfeczMXafL-nqb6D_nSbA6W3AyY-Z37P_E_jqPFrGFnk5vJeXTg_iDLVxI_zGFCyUeyPsVtj4FPUFexJAvaRjjGBGKto5G7gYk
references:
- https://mrxn.net/jswz/sobey-jztEditorScore-queryEditorScoreRank-sqli.html
- https://cn-sec.com/archives/4508693.html
- https://mrxn.net/jswz/sobey-Jzt-Business-userBusinessNumList-sqli.html
- https://github.com/eeeeeeeeee-code/POC
- https://mrxn.net/tag/%E6%BC%8F%E6%B4%9E/page/11
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.10
---

# 索贝融媒体 /sobey-mchEditor/mch/jztEditorScore/queryEditorScoreRank SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/C0vV6YAItyjrtrI_Duz4Gyv3ymxqxFiXfROl_rfeczMXafL-nqb6D_nSbA6W3AyY-Z37P_E_jqPFrGFnk5vJeXTg_iDLVxI_zGFCyUeyPsVtj4FPUFexJAvaRjjGBGKto5G7gYk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：索贝融媒体
- **收录日期**：2025-09-26
- **PoC 状态**：Not yet public

## 描述

索贝融媒体是一款用于媒体内容编辑和管理的系统。该系统中的/sobey-mchEditor/mch/jztEditorScore/queryEditorScoreRank接口存在SQL注入漏洞，由于未对targetUserType参数进行充分过滤，攻击者可通过构造恶意SQL语句获取数据库敏感信息，可能导致数据库被完全控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/sobey-jztEditorScore-queryEditorScoreRank-sqli.html
- https://cn-sec.com/archives/4508693.html
- https://mrxn.net/jswz/sobey-Jzt-Business-userBusinessNumList-sqli.html
- https://github.com/eeeeeeeeee-code/POC
- https://mrxn.net/tag/%E6%BC%8F%E6%B4%9E/page/11
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.10
