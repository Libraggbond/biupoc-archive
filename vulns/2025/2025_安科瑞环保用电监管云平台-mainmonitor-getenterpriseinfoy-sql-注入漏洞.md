---
title: 安科瑞环保用电监管云平台 /MainMonitor/GetEnterpriseInfoY SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 安科瑞环保用电监管云平台
published: '2025-05-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/cWLfjEtCA2ZggNZNWIdLzO-IHg73QFt3bSaugsGoB1GQvFPK_-dMIahpFLUrzSZ-7BX8fhxjzll3zd1MK1QqO0r1ttkY1JSpnMSuzAq_QGxiAegcbwkBnYUg32XWg2e8y5Iwdfo5yPI9H83Ynt5WOg
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E5%AE%89%E7%A7%91%E7%91%9E/%E5%AE%89%E7%A7%91%E7%91%9E%E7%8E%AF%E4%BF%9D%E7%94%A8%E7%94%B5%E7%9B%91%E7%AE%A1%E4%BA%91%E5%B9%B3%E5%8F%B0etEnterpriseInfoY%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3709193.html
- https://www.ddpoc.com/DVB-2024-8643.html
- https://download.csdn.net/blog/column/12845133/144728884
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%AE%89%E7%A7%91%E7%91%9E/%E5%AE%89%E7%A7%91%E7%91%9E%E7%8E%AF%E4%BF%9D%E7%94%A8%E7%94%B5%E7%9B%91%E7%AE%A1%E4%BA%91%E5%B9%B3%E5%8F%B0GetEnterpriseInfoById%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3503769.html
- https://cn-sec.com/archives/3469965.html
---

# 安科瑞环保用电监管云平台 /MainMonitor/GetEnterpriseInfoY SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/cWLfjEtCA2ZggNZNWIdLzO-IHg73QFt3bSaugsGoB1GQvFPK_-dMIahpFLUrzSZ-7BX8fhxjzll3zd1MK1QqO0r1ttkY1JSpnMSuzAq_QGxiAegcbwkBnYUg32XWg2e8y5Iwdfo5yPI9H83Ynt5WOg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：安科瑞环保用电监管云平台
- **收录日期**：2025-05-16
- **PoC 状态**：Not yet public

## 描述

AcrelCloud-3000环保用电监管云平台依托创新的物联网电力传感技术，实时采集企业总用电、生产设备及环保治理设备用电数据，通过关联分析、超限分析、停电分析、停限产分析，结合及时发现环保治理设备未开启、异常关闭及减速、空转、降频等异常情况，同时通过数据分析还可以实时监控限产和停产整治企业运行状态，用户可以利用PC、手机、平板电脑等多种终端实现对平台的访问。安科瑞环保用电监管云平台 GetEnterpriseInfoY&nbsp;接口存在SQL注入漏洞

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E5%AE%89%E7%A7%91%E7%91%9E/%E5%AE%89%E7%A7%91%E7%91%9E%E7%8E%AF%E4%BF%9D%E7%94%A8%E7%94%B5%E7%9B%91%E7%AE%A1%E4%BA%91%E5%B9%B3%E5%8F%B0etEnterpriseInfoY%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3709193.html
- https://www.ddpoc.com/DVB-2024-8643.html
- https://download.csdn.net/blog/column/12845133/144728884
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%AE%89%E7%A7%91%E7%91%9E/%E5%AE%89%E7%A7%91%E7%91%9E%E7%8E%AF%E4%BF%9D%E7%94%A8%E7%94%B5%E7%9B%91%E7%AE%A1%E4%BA%91%E5%B9%B3%E5%8F%B0GetEnterpriseInfoById%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3503769.html
- https://cn-sec.com/archives/3469965.html
