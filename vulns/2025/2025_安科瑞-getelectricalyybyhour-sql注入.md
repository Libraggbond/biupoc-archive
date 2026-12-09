---
title: 安科瑞-GetElectricalYYByHour-SQL注入
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 安科瑞
published: '2025-08-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/hkJIvCCHWeGeKjryX0jzzJOJRxxjrjPUatl97Au17tDPbrw0LrmXmxhdYIBiznO_C4SYEteOiWpUeR2SV89x3386
references:
- https://ddpoc.com/DVB-2025-9997.html
- https://47.114.112.33/DVB-2025-10010.html
- https://www.ddpoc.com/DVB-2026-10665.html
- https://www.gm7.org/archives/32778
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E5%AE%89%E7%A7%91%E7%91%9E/%E5%AE%89%E7%A7%91%E7%91%9E%E7%8E%AF%E4%BF%9D%E7%94%A8%E7%94%B5%E7%9B%91%E7%AE%A1%E4%BA%91%E5%B9%B3%E5%8F%B0GetEnterpriseInfoById%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/adysec/POC/blob/main/wpoc/%E5%AE%89%E7%A7%91%E7%91%9E/%E5%AE%89%E7%A7%91%E7%91%9E%E7%8E%AF%E4%BF%9D%E7%94%A8%E7%94%B5%E7%9B%91%E7%AE%A1%E4%BA%91%E5%B9%B3%E5%8F%B0etEnterpriseInfoY%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
---

# 安科瑞-GetElectricalYYByHour-SQL注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/hkJIvCCHWeGeKjryX0jzzJOJRxxjrjPUatl97Au17tDPbrw0LrmXmxhdYIBiznO_C4SYEteOiWpUeR2SV89x3386) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：安科瑞
- **收录日期**：2025-08-24
- **PoC 状态**：Not yet public

## 描述

安科瑞环保用电监管云平台 GetElectricalYYByHour接口处存在sql注入漏洞，攻击者可以获取大量数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://ddpoc.com/DVB-2025-9997.html
- https://47.114.112.33/DVB-2025-10010.html
- https://www.ddpoc.com/DVB-2026-10665.html
- https://www.gm7.org/archives/32778
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E5%AE%89%E7%A7%91%E7%91%9E/%E5%AE%89%E7%A7%91%E7%91%9E%E7%8E%AF%E4%BF%9D%E7%94%A8%E7%94%B5%E7%9B%91%E7%AE%A1%E4%BA%91%E5%B9%B3%E5%8F%B0GetEnterpriseInfoById%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/adysec/POC/blob/main/wpoc/%E5%AE%89%E7%A7%91%E7%91%9E/%E5%AE%89%E7%A7%91%E7%91%9E%E7%8E%AF%E4%BF%9D%E7%94%A8%E7%94%B5%E7%9B%91%E7%AE%A1%E4%BA%91%E5%B9%B3%E5%8F%B0etEnterpriseInfoY%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
