---
title: WookTeam 在线团队协作工具 Searchinfo 未授权 SQL注入漏洞
cve: ''
severity: 高危
type: ''
vendor: ''
product: WookTeam
published: '2024-08-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/YHXo8obc6RYHYSI8K9J0GnB1_MTNZaTR0pEmhuIIZd3n7cVJhZrofyuWKGL0o6HfK-BnV3tbZqr3smzciNMZf1MLYDn5VQSB7fNe_TQWockkKU0dlP3Qs8yod4gVFEPf_Q
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/WookTeam%E8%BD%BB%E9%87%8F%E7%BA%A7%E7%9A%84%E5%9B%A2%E9%98%9F%E5%9C%A8%E7%BA%BF%E5%8D%8F%E4%BD%9C%E7%B3%BB%E7%BB%9F/WookTeam%E8%BD%BB%E9%87%8F%E7%BA%A7%E7%9A%84%E5%9B%A2%E9%98%9F%E5%9C%A8%E7%BA%BF%E5%8D%8F%E4%BD%9C%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3searchinfo%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/m0_62828084/article/details/145537167
- http://cn-sec.com/archives/tag/wookteam
- https://github.com/Mr-xn/Penetration_Testing_POC/blob/master/books/wookteam%E5%8D%8F%E4%BD%9C%E5%B9%B3%E5%8F%B0searchinfo%E6%8E%A5%E5%8F%A3SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90.html
- https://cn-sec.com/archives/3121345.html
- https://blog.csdn.net/qq_48368964/article/details/141369886
- https://blog.csdn.net/weixin_45790890/article/details/141334068
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://www.scribd.com/document/870380103/2025-Attack-Defense-Vulnerability-List
- https://github.com/Sec-Fork/POC-eeee/blob/main/wpoc/WookTeam%E8%BD%BB%E9%87%8F%E7%BA%A7%E7%9A%84%E5%9B%A2%E9%98%9F%E5%9C%A8%E7%BA%BF%E5%8D%8F%E4%BD%9C%E7%B3%BB%E7%BB%9F/WookTeam%E8%BD%BB%E9%87%8F%E7%BA%A7%E7%9A%84%E5%9B%A2%E9%98%9F%E5%9C%A8%E7%BA%BF%E5%8D%8F%E4%BD%9C%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3searchinfo%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
---

# WookTeam 在线团队协作工具 Searchinfo 未授权 SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/YHXo8obc6RYHYSI8K9J0GnB1_MTNZaTR0pEmhuIIZd3n7cVJhZrofyuWKGL0o6HfK-BnV3tbZqr3smzciNMZf1MLYDn5VQSB7fNe_TQWockkKU0dlP3Qs8yod4gVFEPf_Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：WookTeam
- **收录日期**：2024-08-15
- **PoC 状态**：Not yet public

## 描述

No description available.

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/WookTeam%E8%BD%BB%E9%87%8F%E7%BA%A7%E7%9A%84%E5%9B%A2%E9%98%9F%E5%9C%A8%E7%BA%BF%E5%8D%8F%E4%BD%9C%E7%B3%BB%E7%BB%9F/WookTeam%E8%BD%BB%E9%87%8F%E7%BA%A7%E7%9A%84%E5%9B%A2%E9%98%9F%E5%9C%A8%E7%BA%BF%E5%8D%8F%E4%BD%9C%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3searchinfo%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/m0_62828084/article/details/145537167
- http://cn-sec.com/archives/tag/wookteam
- https://github.com/Mr-xn/Penetration_Testing_POC/blob/master/books/wookteam%E5%8D%8F%E4%BD%9C%E5%B9%B3%E5%8F%B0searchinfo%E6%8E%A5%E5%8F%A3SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90.html
- https://cn-sec.com/archives/3121345.html
- https://blog.csdn.net/qq_48368964/article/details/141369886
- https://blog.csdn.net/weixin_45790890/article/details/141334068
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://www.scribd.com/document/870380103/2025-Attack-Defense-Vulnerability-List
- https://github.com/Sec-Fork/POC-eeee/blob/main/wpoc/WookTeam%E8%BD%BB%E9%87%8F%E7%BA%A7%E7%9A%84%E5%9B%A2%E9%98%9F%E5%9C%A8%E7%BA%BF%E5%8D%8F%E4%BD%9C%E7%B3%BB%E7%BB%9F/WookTeam%E8%BD%BB%E9%87%8F%E7%BA%A7%E7%9A%84%E5%9B%A2%E9%98%9F%E5%9C%A8%E7%BA%BF%E5%8D%8F%E4%BD%9C%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3searchinfo%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
