---
title: justcall集时通讯呼叫中心系统 userweb/index.php-SQL注入C
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: justcall集时通讯呼叫中心系统
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/vNOC8la884K2ApuoKIZt4D8treIAadkgQjz_9fbpNX0SwHC3hxlmF1Ifas6iQsUnXJ8ttuS-bX4hpNWpgW1BMB5KecRdyUNMwy097nxVQ_hOQA1gP0-EEShSFayreQ
references:
- https://www.ddpoc.com/DVB-2021-1895.html
---

# justcall集时通讯呼叫中心系统 userweb/index.php-SQL注入C

> 数据来源：[BiuPoC](https://poc.biu.life/ti/vNOC8la884K2ApuoKIZt4D8treIAadkgQjz_9fbpNX0SwHC3hxlmF1Ifas6iQsUnXJ8ttuS-bX4hpNWpgW1BMB5KecRdyUNMwy097nxVQ_hOQA1gP0-EEShSFayreQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：justcall集时通讯呼叫中心系统
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】justcall集时通讯呼叫中心系统 【漏洞描述】justcall集时通讯呼叫中心系统的userweb/index.php文件module=Outbound&action=AjaxOptions&topic_id=参数存在sql注入漏洞，可造成信息数据泄露，攻击者可利用该漏洞执行SQL指令，甚至入侵服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-1895.html
