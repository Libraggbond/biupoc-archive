---
title: EasyCVR视频管理平台任意用户添加漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: ''
product: EasyCVR
published: '2024-11-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/5yVk2QP1TvRy7iZ7J5tHci22die5ai5Ha7mgIVgZQhO26qQMLYN0Vy_T8PUJteTQBbrEvnitp0Zf3nfgUunV5ToqV3t-fiRmb4E4eA
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/EasyCVR%E8%A7%86%E9%A2%91%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0/EasyCVR%E8%A7%86%E9%A2%91%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E7%94%A8%E6%88%B7%E6%B7%BB%E5%8A%A0%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/LeouMaster/p/18212927
- https://gitee.com/hxyue/POC1/blob/main/EasyCVR%E8%A7%86%E9%A2%91%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E7%94%A8%E6%88%B7%E6%B7%BB%E5%8A%A0%E6%BC%8F%E6%B4%9E.md
- https://ddpoc.com/DVB-2025-8843.html
- https://cn-sec.com/archives/5062375.html
- https://cn-sec.com/archives/2803448.html
- https://github.com/zan8in/wy876-POC/blob/main/EasyCVR%E8%A7%86%E9%A2%91%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0/EasyCVR%20%E8%A7%86%E9%A2%91%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E7%94%A8%E6%88%B7%E6%B7%BB%E5%8A%A0%E6%BC%8F%E6%B4%9E.md
---

# EasyCVR视频管理平台任意用户添加漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5yVk2QP1TvRy7iZ7J5tHci22die5ai5Ha7mgIVgZQhO26qQMLYN0Vy_T8PUJteTQBbrEvnitp0Zf3nfgUunV5ToqV3t-fiRmb4E4eA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：EasyCVR
- **收录日期**：2024-11-20
- **PoC 状态**：Not yet public

## 描述

EasyCVR 视频管理平台是 TSINGSEE 青犀视频旗下一款软硬一体的产品，可提供多协议的设备接入、采集、AI 智能检测、处理、分发等服务，攻击者可通过`/api/v1/adduser`接口添加管理员账户

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/EasyCVR%E8%A7%86%E9%A2%91%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0/EasyCVR%E8%A7%86%E9%A2%91%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E7%94%A8%E6%88%B7%E6%B7%BB%E5%8A%A0%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/LeouMaster/p/18212927
- https://gitee.com/hxyue/POC1/blob/main/EasyCVR%E8%A7%86%E9%A2%91%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E7%94%A8%E6%88%B7%E6%B7%BB%E5%8A%A0%E6%BC%8F%E6%B4%9E.md
- https://ddpoc.com/DVB-2025-8843.html
- https://cn-sec.com/archives/5062375.html
- https://cn-sec.com/archives/2803448.html
- https://github.com/zan8in/wy876-POC/blob/main/EasyCVR%E8%A7%86%E9%A2%91%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0/EasyCVR%20%E8%A7%86%E9%A2%91%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E7%94%A8%E6%88%B7%E6%B7%BB%E5%8A%A0%E6%BC%8F%E6%B4%9E.md
