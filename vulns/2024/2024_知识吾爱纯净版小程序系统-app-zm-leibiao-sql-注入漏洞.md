---
title: 知识吾爱纯净版小程序系统 /app/zm/leibiao SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 知识吾爱纯净版小程序系统
published: '2024-11-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Ku_MlpXxNNEeHEeWb_gU_DBHU4R-VPrZ3sW4HTm0BxnMmewezQTlYmBRT7nqErPnonp6iFYxIDgNUmQBg3u3o1HHr6o8RMkVuaWYhncbnqCZJb2tkIS_h2Y0Pdq6aiPA
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%8F%91%E5%8D%A1%E7%BD%91%E7%B3%BB%E7%BB%9F/%E7%9F%A5%E8%AF%86%E5%90%BE%E7%88%B1%E7%BA%AF%E5%87%80%E7%89%88%E5%B0%8F%E7%A8%8B%E5%BA%8F%E7%B3%BB%E7%BB%9Fleibiao%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://ddpoc.com/DVB-2024-8407.html
- https://cn-sec.com/archives/3350104.html
- https://cn-sec.com/archives/3249031.html
- https://blog.csdn.net/xc_214/article/details/143207912
- https://github.com/Nriver/wy876-POC
- https://cn-sec.com/archives/tag/xve/page/2
---

# 知识吾爱纯净版小程序系统 /app/zm/leibiao SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Ku_MlpXxNNEeHEeWb_gU_DBHU4R-VPrZ3sW4HTm0BxnMmewezQTlYmBRT7nqErPnonp6iFYxIDgNUmQBg3u3o1HHr6o8RMkVuaWYhncbnqCZJb2tkIS_h2Y0Pdq6aiPA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：知识吾爱纯净版小程序系统
- **收录日期**：2024-11-15
- **PoC 状态**：Not yet public

## 描述

知识吾爱纯净版小程序系统的 /app/zm/leibiao 接口存在SQL注入漏洞，攻击者可以通过该漏洞获取数据库中的敏感信息，甚至在高权限的情况下可能进一步控制服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%8F%91%E5%8D%A1%E7%BD%91%E7%B3%BB%E7%BB%9F/%E7%9F%A5%E8%AF%86%E5%90%BE%E7%88%B1%E7%BA%AF%E5%87%80%E7%89%88%E5%B0%8F%E7%A8%8B%E5%BA%8F%E7%B3%BB%E7%BB%9Fleibiao%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://ddpoc.com/DVB-2024-8407.html
- https://cn-sec.com/archives/3350104.html
- https://cn-sec.com/archives/3249031.html
- https://blog.csdn.net/xc_214/article/details/143207912
- https://github.com/Nriver/wy876-POC
- https://cn-sec.com/archives/tag/xve/page/2
