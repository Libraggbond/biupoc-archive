---
title: VMware vCenter Server DCERPC 身份验证指针偏移越界漏洞
cve: ''
severity: 高危
type: Code-execution
vendor: vmware
product: VMware vCenter Server
published: '2024-04-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/HY7eOyCBMhevMDYk7JeLWk9Omm_lxsfzhEgI-kkTd6Bq7N6F1eFCAevCiTf1vlilFH3uFrWu9pRqevbe3wiIsrTChLZe9QK9Sw_6gda9HYExwtlmBdyDbED4kEY
references: []
---

# VMware vCenter Server DCERPC 身份验证指针偏移越界漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/HY7eOyCBMhevMDYk7JeLWk9Omm_lxsfzhEgI-kkTd6Bq7N6F1eFCAevCiTf1vlilFH3uFrWu9pRqevbe3wiIsrTChLZe9QK9Sw_6gda9HYExwtlmBdyDbED4kEY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Code-execution
- **影响产品**：VMware vCenter Server
- **收录日期**：2024-04-11
- **PoC 状态**：Not yet public

## 描述

VMware vCenter Server中存在指针偏移越界漏洞.该漏洞是由于对DCERPC数据包中用户提供的数据校验不正确导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
