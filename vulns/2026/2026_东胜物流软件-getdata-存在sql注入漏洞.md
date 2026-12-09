---
title: 东胜物流软件 GetData 存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 东胜
product: 东胜物流软件GetData
published: '2026-03-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/5s6S4lRFGN43Ag0kFAXRi2yZG-Xjgli8IU_thKXmIGfluWS9Ab3IvBRcg5S52QaXpDiaiqdi85NRwIM3DX1nTtiEmAX4RYiHrUsP
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B8%9C%E8%83%9C%E7%89%A9%E6%B5%81%E8%BD%AF%E4%BB%B6/%E4%B8%9C%E8%83%9C%E7%89%A9%E6%B5%81%E8%BD%AF%E4%BB%B6GetDataListCA%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2023-5120.html
- https://itec.tsyzh.edu.cn/info/1005/1100.htm
- https://cn-sec.com/archives/5069090.html
- https://www.secevery.com/toBugInfo?id=1856621757140353025
- https://cn-sec.com/archives/2518629.html
- https://www.ddpoc.com/DVB-2023-5086.html
- https://ddpoc.com/DVB-2024-8456.html
- https://cn-sec.com/archives/3423519.html
---

# 东胜物流软件 GetData 存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5s6S4lRFGN43Ag0kFAXRi2yZG-Xjgli8IU_thKXmIGfluWS9Ab3IvBRcg5S52QaXpDiaiqdi85NRwIM3DX1nTtiEmAX4RYiHrUsP) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：东胜物流软件GetData
- **收录日期**：2026-03-21
- **PoC 状态**：Not yet public

## 描述

东胜物流软件是一款集订单管理、仓库管理、运输管理、关务协同、集装箱调度等多功能于一体的物流管理软件。青岛东胜伟业软件有限公司东胜物流软件存在SQL注入漏洞，攻击者可利用漏洞获取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B8%9C%E8%83%9C%E7%89%A9%E6%B5%81%E8%BD%AF%E4%BB%B6/%E4%B8%9C%E8%83%9C%E7%89%A9%E6%B5%81%E8%BD%AF%E4%BB%B6GetDataListCA%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2023-5120.html
- https://itec.tsyzh.edu.cn/info/1005/1100.htm
- https://cn-sec.com/archives/5069090.html
- https://www.secevery.com/toBugInfo?id=1856621757140353025
- https://cn-sec.com/archives/2518629.html
- https://www.ddpoc.com/DVB-2023-5086.html
- https://ddpoc.com/DVB-2024-8456.html
- https://cn-sec.com/archives/3423519.html
