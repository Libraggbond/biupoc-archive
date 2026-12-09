---
title: 唐山平升电子水库监管平台 /WebServices/SIMMaintainService.asmx/GetAllRechargeRecordsBySIMCardId SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 唐山平升电子水库监管平台
published: '2024-11-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/34hYLRnWdsSSmjZCMUUKLofJnLN0rE5pwmDahusqjntZzr6de5c-xDYn8hCcsvj-U6bdD516rDkXpgj1j7_wIcoWhTLIIuQh6mNcWQbNWf7Qy8MCm9-OcXy4gGJPbgx58n24lL7f-9BLpPZLYooiOCLK3K5U0HNmm0XpMxhz_wzi-OgrrxCcRRyA5E4
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%B9%B3%E5%8D%87%E7%94%B5%E5%AD%90%E6%B0%B4%E5%BA%93%E7%9B%91%E7%AE%A1%E5%B9%B3%E5%8F%B0/%E5%B9%B3%E5%8D%87%E7%94%B5%E5%AD%90%E6%B0%B4%E5%BA%93%E7%9B%91%E7%AE%A1%E5%B9%B3%E5%8F%B0GetAllRechargeRecordsBySIMCardId%E6%8E%A5%E5%8F%A3%E5%A4%84%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2023-5585.html
- https://github.com/zan8in/pxplan/blob/main/goby_pocs/10-13-crack/redteam_20230316121609/CVD-2022-5560.go
- https://www.hillstonenet.com/subscription-security-services/ips-update-service/2_1_566.html
---

# 唐山平升电子水库监管平台 /WebServices/SIMMaintainService.asmx/GetAllRechargeRecordsBySIMCardId SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/34hYLRnWdsSSmjZCMUUKLofJnLN0rE5pwmDahusqjntZzr6de5c-xDYn8hCcsvj-U6bdD516rDkXpgj1j7_wIcoWhTLIIuQh6mNcWQbNWf7Qy8MCm9-OcXy4gGJPbgx58n24lL7f-9BLpPZLYooiOCLK3K5U0HNmm0XpMxhz_wzi-OgrrxCcRRyA5E4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：唐山平升电子水库监管平台
- **收录日期**：2024-11-21
- **PoC 状态**：Not yet public

## 描述

唐山平升电子水库监管平台通过实时监测、预警系统和远程控制等功能，为水库管理部门提供了一种全面、高效的数字化解决方案，帮助他们更好地管理和监控水库，确保水库的安全运行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%B9%B3%E5%8D%87%E7%94%B5%E5%AD%90%E6%B0%B4%E5%BA%93%E7%9B%91%E7%AE%A1%E5%B9%B3%E5%8F%B0/%E5%B9%B3%E5%8D%87%E7%94%B5%E5%AD%90%E6%B0%B4%E5%BA%93%E7%9B%91%E7%AE%A1%E5%B9%B3%E5%8F%B0GetAllRechargeRecordsBySIMCardId%E6%8E%A5%E5%8F%A3%E5%A4%84%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2023-5585.html
- https://github.com/zan8in/pxplan/blob/main/goby_pocs/10-13-crack/redteam_20230316121609/CVD-2022-5560.go
- https://www.hillstonenet.com/subscription-security-services/ips-update-service/2_1_566.html
