---
title: 通天星CMSV6车载视频监控平台 getImage 任意文件读取漏洞
cve: ''
severity: 中危
type: 任意文件读取,信息泄漏
vendor: ''
product: 通天星CMSV6 车载视频监控平台
published: '2024-02-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/uT_a9dy7K9WW1cWb4J06WjuN172KEyFr0KqGa8QwMc9wn0SEXKJH8-mm2ltJ-E81LUM-WpvyhsA7D3O2Qg_J-zjqg2bENzKZgtZdfdY63uPB9OaDJXboDMAenEQD1od0k6qh
references:
- https://www.ddpoc.com/DVB-2024-6232.html
---

# 通天星CMSV6车载视频监控平台 getImage 任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/uT_a9dy7K9WW1cWb4J06WjuN172KEyFr0KqGa8QwMc9wn0SEXKJH8-mm2ltJ-E81LUM-WpvyhsA7D3O2Qg_J-zjqg2bENzKZgtZdfdY63uPB9OaDJXboDMAenEQD1od0k6qh) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：任意文件读取,信息泄漏
- **影响产品**：通天星CMSV6 车载视频监控平台
- **收录日期**：2024-02-26
- **PoC 状态**：Not yet public

## 描述

通天星CMSV6车载视频监控平台StandardReportMediaAction_getImage.action接口处任意文件读取漏洞，未经身份认证的攻击者可以通过此漏洞获取系统内部敏感文件信息，使系统处于极不安全状态。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-6232.html
