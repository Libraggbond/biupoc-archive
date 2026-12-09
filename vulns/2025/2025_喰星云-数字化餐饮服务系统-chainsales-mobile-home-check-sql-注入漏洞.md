---
title: 喰星云·数字化餐饮服务系统 /chainsales/mobile/home/check SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: ''
product: 吞噬星云
published: '2025-12-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/JvZdqg7RL0bNzuVtIWM7--M-cOBmSFOQN9RHDKguNHsYOroxycEMruGxHs7EY7IiEoaS8WbHOTY0vBNvpR1ZfUGnrav8cnEjeodoKatNidjbub0eni6Rcy-luhUBZ59unFjsERbie5W8RRdfnSynrA
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%96%B0%E6%98%9F%E4%BA%91%C2%B7%E6%95%B0%E5%AD%97%E5%8C%96%E9%A4%90%E9%A5%AE%E6%9C%8D%E5%8A%A1%E7%B3%BB%E7%BB%9F/%E5%96%B0%E6%98%9F%E4%BA%91%C2%B7%E6%95%B0%E5%AD%97%E5%8C%96%E9%A4%90%E9%A5%AE%E6%9C%8D%E5%8A%A1%E7%B3%BB%E7%BB%9Fhome_check%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5.md
- https://www.ddpoc.com/DVB-2025-10422.html
---

# 喰星云·数字化餐饮服务系统 /chainsales/mobile/home/check SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/JvZdqg7RL0bNzuVtIWM7--M-cOBmSFOQN9RHDKguNHsYOroxycEMruGxHs7EY7IiEoaS8WbHOTY0vBNvpR1ZfUGnrav8cnEjeodoKatNidjbub0eni6Rcy-luhUBZ59unFjsERbie5W8RRdfnSynrA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：吞噬星云
- **收录日期**：2025-12-19
- **PoC 状态**：Not yet public

## 描述

喰星云·数字化餐饮服务系统的home_check接口存在SQL注入漏洞。攻击者可以通过向/chainsales/mobile/home/check路径发送恶意构造的POST请求，在name参数中注入SQL语句。该漏洞利用GTID_SUBSET和CONCAT函数来执行SQL命令，未对用户输入进行有效过滤和验证，导致数据库查询可被操纵。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%96%B0%E6%98%9F%E4%BA%91%C2%B7%E6%95%B0%E5%AD%97%E5%8C%96%E9%A4%90%E9%A5%AE%E6%9C%8D%E5%8A%A1%E7%B3%BB%E7%BB%9F/%E5%96%B0%E6%98%9F%E4%BA%91%C2%B7%E6%95%B0%E5%AD%97%E5%8C%96%E9%A4%90%E9%A5%AE%E6%9C%8D%E5%8A%A1%E7%B3%BB%E7%BB%9Fhome_check%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5.md
- https://www.ddpoc.com/DVB-2025-10422.html
