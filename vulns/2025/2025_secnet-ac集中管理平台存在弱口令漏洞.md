---
title: secnet-AC集中管理平台存在弱口令漏洞
cve: ''
severity: 中危
type: 弱口令
vendor: ''
product: secnet AC
published: '2025-03-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/bK0-HF-B3lG5MwTD4d-2cZLLaIf9dDaokr-w06NV0PQ2IPranSScTPvb01nZj0vY55PRomEo9CaAy8jJKxIHUfBDyonnIt5ldVeV
references:
- https://www.ddpoc.com/DVB-2025-8982.html
- https://blog.csdn.net/weixin_39747595/article/details/112613128
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-00876
- https://avd.aliyun.com/detail?id=AVD-2021-895644
- https://www.cnblogs.com/hmesed/p/16306830.html
- https://blog.csdn.net/2301_80115097/article/details/137101641
- https://cn-sec.com/archives/2168633.html
- https://github.com/ywe525/POC-2025/blob/main/%E8%B7%AF%E7%94%B1%E5%99%A8/AC%E9%9B%86%E4%B8%AD%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0%E6%9C%AA%E6%8E%88%E6%9D%83%E6%BC%8F%E6%B4%9E.md
- https://stack.chaitin.com/vuldb/detail/7dfad60b-b89e-4908-90e6-2f774893dbd1
---

# secnet-AC集中管理平台存在弱口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/bK0-HF-B3lG5MwTD4d-2cZLLaIf9dDaokr-w06NV0PQ2IPranSScTPvb01nZj0vY55PRomEo9CaAy8jJKxIHUfBDyonnIt5ldVeV) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：弱口令
- **影响产品**：secnet AC
- **收录日期**：2025-03-19
- **PoC 状态**：Not yet public

## 描述

secnet安网智能AC管理系统是广州安网通信技术有限公司的无线AP管理系统。secnet-AC集中管理平台存在弱口令漏洞，攻击者可以使用默认的弱密码登录管理平台，从而获得系统管理权限，可能导致敏感信息泄露、设备配置被篡改等安全问题。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2025-8982.html
- https://blog.csdn.net/weixin_39747595/article/details/112613128
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-00876
- https://avd.aliyun.com/detail?id=AVD-2021-895644
- https://www.cnblogs.com/hmesed/p/16306830.html
- https://blog.csdn.net/2301_80115097/article/details/137101641
- https://cn-sec.com/archives/2168633.html
- https://github.com/ywe525/POC-2025/blob/main/%E8%B7%AF%E7%94%B1%E5%99%A8/AC%E9%9B%86%E4%B8%AD%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0%E6%9C%AA%E6%8E%88%E6%9D%83%E6%BC%8F%E6%B4%9E.md
- https://stack.chaitin.com/vuldb/detail/7dfad60b-b89e-4908-90e6-2f774893dbd1
