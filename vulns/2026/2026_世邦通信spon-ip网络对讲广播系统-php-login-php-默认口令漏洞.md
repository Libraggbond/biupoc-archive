---
title: 世邦通信SPON-IP网络对讲广播系统 /php/login.php 默认口令漏洞
cve: ''
severity: 严重
type: 默认口令
vendor: ''
product: 世邦通信SPON-IP网络对讲广播系统
published: '2026-06-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/kXeE4JiDrX67eRq2ypy8SOF4tmLCb7jzT-rB627dY7FgPazX-ne_0M-g67lUb8cfaoVNxwsLGIoEvQogpN8fiDpl3u2QOlhj3f3mC7vllFmJB9glj6uru3qaY2eFXnISXrXdJ3xAM0Y
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B8%96%E9%82%A6%E9%80%9A%E4%BF%A1/%E4%B8%96%E9%82%A6%E9%80%9A%E4%BF%A1SPON-IP%E7%BD%91%E7%BB%9C%E5%AF%B9%E8%AE%B2%E5%B9%BF%E6%92%AD%E7%B3%BB%E7%BB%9Faddmediadata.php%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E(XVE-2024-19281).md
- https://blog.csdn.net/qq_36618918/article/details/135505213
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E4%B8%96%E9%82%A6%E9%80%9A%E4%BF%A1/%E4%B8%96%E9%82%A6%E9%80%9A%E4%BF%A1SPON-IP%E7%BD%91%E7%BB%9C%E5%AF%B9%E8%AE%B2%E5%B9%BF%E6%92%AD%E7%B3%BB%E7%BB%9Faddscenedata.php%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.spon.com.cn/zstt/1585.html
- https://blog.csdn.net/qq_36618918/article/details/135505868
- https://cn-sec.com/archives/2860403.html
- https://www.ddpoc.com/DVB-2022-3218.html
---

# 世邦通信SPON-IP网络对讲广播系统 /php/login.php 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/kXeE4JiDrX67eRq2ypy8SOF4tmLCb7jzT-rB627dY7FgPazX-ne_0M-g67lUb8cfaoVNxwsLGIoEvQogpN8fiDpl3u2QOlhj3f3mC7vllFmJB9glj6uru3qaY2eFXnISXrXdJ3xAM0Y) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：默认口令
- **影响产品**：世邦通信SPON-IP网络对讲广播系统
- **收录日期**：2026-06-05
- **PoC 状态**：Not yet public

## 描述

世邦通信是一家专注于IP通信领域的国家级高新技术企业，其SPON-IP网络对讲广播系统是基于IP网络技术的专业对讲广播解决方案，集成了对讲、广播、报警、监控等多种功能模块，支持跨网段、跨路由的通信，广泛应用于学校、医院、监狱、金融、交通、电力等行业的安防对讲和公共广播场景。世邦通信SPON-IP网络对讲广播系统 /php/login.php 接口存在默认口令漏洞，攻击者可利用默认凭据登录系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B8%96%E9%82%A6%E9%80%9A%E4%BF%A1/%E4%B8%96%E9%82%A6%E9%80%9A%E4%BF%A1SPON-IP%E7%BD%91%E7%BB%9C%E5%AF%B9%E8%AE%B2%E5%B9%BF%E6%92%AD%E7%B3%BB%E7%BB%9Faddmediadata.php%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E(XVE-2024-19281).md
- https://blog.csdn.net/qq_36618918/article/details/135505213
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E4%B8%96%E9%82%A6%E9%80%9A%E4%BF%A1/%E4%B8%96%E9%82%A6%E9%80%9A%E4%BF%A1SPON-IP%E7%BD%91%E7%BB%9C%E5%AF%B9%E8%AE%B2%E5%B9%BF%E6%92%AD%E7%B3%BB%E7%BB%9Faddscenedata.php%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.spon.com.cn/zstt/1585.html
- https://blog.csdn.net/qq_36618918/article/details/135505868
- https://cn-sec.com/archives/2860403.html
- https://www.ddpoc.com/DVB-2022-3218.html
