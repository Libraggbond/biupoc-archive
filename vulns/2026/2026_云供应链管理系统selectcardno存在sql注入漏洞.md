---
title: 云供应链管理系统selectCardNo存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 云供应链管理系统
published: '2026-06-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/cM5Vkr38OAk1fOzeWvSw5vDnv8JK7--VmMzvOBIpznRPRZDBxRTp3iulK8QKQYyjNUMVw-K8hUyMFYBazAdqcdExmozSq31mzUHoaKkXFvkm2PBR
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%A7%92%E4%BC%98%E7%A7%91%E6%8A%80/%E7%A7%92%E4%BC%98%E7%A7%91%E6%8A%80-%E4%BE%9B%E5%BA%94%E9%93%BE%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FdoAction%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/tdragon6/p/17749946.html
- https://blog.csdn.net/user_hs/article/details/143063377
- https://stack.chaitin.com/vuldb/detail/5d597ea5-4955-4559-ad7d-6849aac9d112
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%99%BA%E4%BA%92%E8%81%94%E7%A7%91%E6%8A%80%E6%9C%89%E9%99%90%E5%85%AC%E5%8F%B8/SRM%E6%99%BA%E8%81%94%E4%BA%91%E9%87%87%E7%B3%BB%E7%BB%9FstatusList%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
---

# 云供应链管理系统selectCardNo存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/cM5Vkr38OAk1fOzeWvSw5vDnv8JK7--VmMzvOBIpznRPRZDBxRTp3iulK8QKQYyjNUMVw-K8hUyMFYBazAdqcdExmozSq31mzUHoaKkXFvkm2PBR) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：云供应链管理系统
- **收录日期**：2026-06-22
- **PoC 状态**：Not yet public

## 描述

上海秒优供应链管理有限公司云供应链管理系统存在SQL注入漏洞，攻击者可以利用该漏洞获取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%A7%92%E4%BC%98%E7%A7%91%E6%8A%80/%E7%A7%92%E4%BC%98%E7%A7%91%E6%8A%80-%E4%BE%9B%E5%BA%94%E9%93%BE%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FdoAction%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/tdragon6/p/17749946.html
- https://blog.csdn.net/user_hs/article/details/143063377
- https://stack.chaitin.com/vuldb/detail/5d597ea5-4955-4559-ad7d-6849aac9d112
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%99%BA%E4%BA%92%E8%81%94%E7%A7%91%E6%8A%80%E6%9C%89%E9%99%90%E5%85%AC%E5%8F%B8/SRM%E6%99%BA%E8%81%94%E4%BA%91%E9%87%87%E7%B3%BB%E7%BB%9FstatusList%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
