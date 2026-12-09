---
title: 用友U8 Cloud lfw.chart 接口 XXE漏洞
cve: ''
severity: 高危
type: XXE
vendor: 用友
product: 用友U8 Cloud
published: '2024-02-21 17:12:27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/voQuwLZFfh8nDKJh7vEGxTTOTGNZR37jS8UCgVtbEhkU9hwyeEEVP2jVyI8U76tH3_zv4fWi7c6gqNbCwmf70_XZ
references:
- https://www.scribd.com/document/870380103/2025-Attack-Defense-Vulnerability-List
- https://github.com/zan8in/wy876-POC/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9FXChangeServlet%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8XXE%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2523557.html
- https://www.cnblogs.com/lovesaber157/p/18186678
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud-smartweb2.showRPCLoadingTip.d%E5%AD%98%E5%9C%A8XXE%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_36618918/article/details/135402449
- https://github.com/Co5mos/nuclei-tps/blob/main/http/vulnerabilities/yonyou/yonyou-u8-cloud-xchangeservlet-xxe.yaml
---

# 用友U8 Cloud lfw.chart 接口 XXE漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/voQuwLZFfh8nDKJh7vEGxTTOTGNZR37jS8UCgVtbEhkU9hwyeEEVP2jVyI8U76tH3_zv4fWi7c6gqNbCwmf70_XZ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：XXE
- **影响产品**：用友U8 Cloud
- **收录日期**：2024-02-21 17:12:27
- **PoC 状态**：Not yet public

## 描述

用友U8 cloud系统lfw.chart接口存在实体注入漏洞，攻击者添加恶意内容，通过易受攻击的代码，就能够攻击包含缺陷的XML处理器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.scribd.com/document/870380103/2025-Attack-Defense-Vulnerability-List
- https://github.com/zan8in/wy876-POC/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9FXChangeServlet%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8XXE%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2523557.html
- https://www.cnblogs.com/lovesaber157/p/18186678
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud-smartweb2.showRPCLoadingTip.d%E5%AD%98%E5%9C%A8XXE%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_36618918/article/details/135402449
- https://github.com/Co5mos/nuclei-tps/blob/main/http/vulnerabilities/yonyou/yonyou-u8-cloud-xchangeservlet-xxe.yaml
