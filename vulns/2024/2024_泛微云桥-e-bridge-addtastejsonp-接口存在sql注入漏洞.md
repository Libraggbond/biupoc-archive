---
title: 泛微云桥 e-Bridge addTasteJsonp 接口存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 泛微
product: 泛微云桥
published: '2024-12-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/nb0onHzQx3G6-gSkHELyOjEyo9f2AvGqDGJEvSVjTddMsPS-9snr-RPDk0LHf1PZ5CcpFtNLASXgLfYm-gYjsWn_lHT1sbfJWwAj1iMi7Xj9_gLBHqBJhaA5
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AE%E4%BA%91%E6%A1%A5e-Bridge%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3addTasteJsonp%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-8598.html
- https://cn-sec.com/archives/3649153.html
- https://blog.csdn.net/jjjj1029056414/article/details/134956568
- https://github.com/laoa1573/wy876/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AE%E4%BA%91%E6%A1%A5%20e-Bridge%20addTaste%E6%8E%A5%E5%8F%A3SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3624288.html
- https://www.ddpoc.com/DVB-2024-5973.html
- https://stack.chaitin.com/vuldb/detail/2a9d1227-1c02-4590-8577-1a83c9a495dd
---

# 泛微云桥 e-Bridge addTasteJsonp 接口存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/nb0onHzQx3G6-gSkHELyOjEyo9f2AvGqDGJEvSVjTddMsPS-9snr-RPDk0LHf1PZ5CcpFtNLASXgLfYm-gYjsWn_lHT1sbfJWwAj1iMi7Xj9_gLBHqBJhaA5) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：泛微云桥
- **收录日期**：2024-12-16
- **PoC 状态**：Not yet public

## 描述

泛微云桥e-BridgeOA是一种基于云计算和移动互联网技术的企业办公自动化（OA）解决方案。它由中国的企业软件开发公司泛微软件开发，旨在帮助企业实现高效的办公管理和协同工作。泛微云桥e-Bridge addTasteJsonp 接口存在SQL注入漏洞，攻击者可获取数据库敏感信息

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AE%E4%BA%91%E6%A1%A5e-Bridge%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3addTasteJsonp%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-8598.html
- https://cn-sec.com/archives/3649153.html
- https://blog.csdn.net/jjjj1029056414/article/details/134956568
- https://github.com/laoa1573/wy876/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AE%E4%BA%91%E6%A1%A5%20e-Bridge%20addTaste%E6%8E%A5%E5%8F%A3SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3624288.html
- https://www.ddpoc.com/DVB-2024-5973.html
- https://stack.chaitin.com/vuldb/detail/2a9d1227-1c02-4590-8577-1a83c9a495dd
