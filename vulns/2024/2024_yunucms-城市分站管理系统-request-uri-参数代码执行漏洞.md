---
title: yunucms 城市分站管理系统 request_uri 参数代码执行漏洞
cve: ''
severity: 中危
type: 远程命令执行
vendor: ''
product: yunucms
published: '2024-02-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/gKFCEsBtB9WwVwPMk6GQMxcjvoJZVBgM7W6SOFTOXyJT4TJyvR5caNqXSOqSScbn6Ya4uh9UeyCHZSNfqUTNITReO5iYTVOldqACw5P_xLzQDHb_c8i9U2JBkriEtPn9
references:
- https://www.ddpoc.com/DVB-2024-6272.html
---

# yunucms 城市分站管理系统 request_uri 参数代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gKFCEsBtB9WwVwPMk6GQMxcjvoJZVBgM7W6SOFTOXyJT4TJyvR5caNqXSOqSScbn6Ya4uh9UeyCHZSNfqUTNITReO5iYTVOldqACw5P_xLzQDHb_c8i9U2JBkriEtPn9) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：远程命令执行
- **影响产品**：yunucms
- **收录日期**：2024-02-27
- **PoC 状态**：Not yet public

## 描述

yunucms是云优网络科技有限公司基于TP5.0框架为核心开发的免费开源的城市分站管理系统系统。yunucms系统v1-2.0.5版本前台wap/index/index方法的request_uri参数存在代码执行漏洞，攻击者可以通过漏洞获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-6272.html
