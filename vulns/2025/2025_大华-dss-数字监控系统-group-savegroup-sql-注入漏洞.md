---
title: 大华 DSS 数字监控系统 group_saveGroup SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,两高一弱2025,盲注
vendor: 大华
product: 大华DSS数字监控系统
published: '2025-08-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/SirY0xMThu0TH0JlcR0ja2FH0fWn81o4RLjnAX5a_TJUOYMlQ7gC8RGOpccZmRM8W3ZCjgP4eWhzWG7gwEi27Zfht0ZQnXTea-PrVaj5ztVmDpo7PaJS
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%A4%A7%E5%8D%8E/%E5%A4%A7%E5%8D%8EDSS%E7%B3%BB%E7%BB%9Fgroup_saveGroup%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3082461.html
- https://blog.csdn.net/qq_36618918/article/details/135123380
- https://github.com/jisec001/da_hua
- https://www.ddpoc.com/DVB-2024-7955.html
- https://cn-sec.com/archives/3094504.html
- https://deded.de/archives/fd32effb-c66d-4ad7-97d8-ade2d57556d7
---

# 大华 DSS 数字监控系统 group_saveGroup SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/SirY0xMThu0TH0JlcR0ja2FH0fWn81o4RLjnAX5a_TJUOYMlQ7gC8RGOpccZmRM8W3ZCjgP4eWhzWG7gwEi27Zfht0ZQnXTea-PrVaj5ztVmDpo7PaJS) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,两高一弱2025,盲注
- **影响产品**：大华DSS数字监控系统
- **收录日期**：2025-08-08
- **PoC 状态**：Not yet public

## 描述

大华 DSS 数字监控系统是一款广泛应用于安防领域的视频监控管理平台。该系统的 /emap/group_saveGroup 接口存在SQL注入漏洞，攻击者可以通过构造恶意请求执行任意SQL命令，可能导致敏感信息泄露或系统被进一步攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%A4%A7%E5%8D%8E/%E5%A4%A7%E5%8D%8EDSS%E7%B3%BB%E7%BB%9Fgroup_saveGroup%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3082461.html
- https://blog.csdn.net/qq_36618918/article/details/135123380
- https://github.com/jisec001/da_hua
- https://www.ddpoc.com/DVB-2024-7955.html
- https://cn-sec.com/archives/3094504.html
- https://deded.de/archives/fd32effb-c66d-4ad7-97d8-ade2d57556d7
