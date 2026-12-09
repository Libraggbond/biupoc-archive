---
title: TuziCMS PhotoController.class.php存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: iCMS
published: '2024-02-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/2Jcwo6IEfbfg-UaNp0PWCp10MLUl2SNW7W9M8s-bID8tEqZMMT70tFFSyefRXwDXMSMz71EHllqoowRivktyP1_4Gs7Gwx1i-ESOoys8rVpm
references:
- https://www.ddpoc.com/DVB-2024-6215.html
---

# TuziCMS PhotoController.class.php存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2Jcwo6IEfbfg-UaNp0PWCp10MLUl2SNW7W9M8s-bID8tEqZMMT70tFFSyefRXwDXMSMz71EHllqoowRivktyP1_4Gs7Gwx1i-ESOoys8rVpm) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：iCMS
- **收录日期**：2024-02-24
- **PoC 状态**：Not yet public

## 描述

TuziCMS是企业网站管理系统，在App/Manage/Controller/PhotoController.class.php中没有进行参数过滤导致存在SQL注入漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-6215.html
