---
title: 北斗主动安全云平台 downloadLogger.action 任意文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: ''
product: 北斗主动安全云平台
published: '2024-03-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/zcC7WIS3thJUwN2KQyUEnagVp0NrNyy6N9qkr6Y8_eVs7vtDa31qmpNSjmLXc9aDg7aAQ69CD3BkSLCRm1oQSL-ZUajAUJwysUn6zj30DEpwvm2eMrKutA4i1bHN9Hvej8z2WbQ
references:
- https://www.ddpoc.com/poc/DVB-2023-5140.html
- https://security.zone.ci/vulns/msec/307904.html
- https://blog.csdn.net/weixin_43567873/article/details/137909997
- https://qkl.seebug.org/vuldb/ssvid-99266
- https://stack.chaitin.com/poc/detail/4186
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%80%9A%E5%A4%A9%E6%98%9F/%E9%80%9A%E5%A4%A9%E6%98%9FCMSV6%E8%BD%A6%E8%BD%BD%E8%A7%86%E9%A2%91%E7%9B%91%E6%8E%A7%E5%B9%B3%E5%8F%B0downloadLogger%E6%8E%A5%E5%8F%A3%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://mp.weixin.qq.com/s?__biz=Mzk2NDkwMDg3Nw==&mid=2247484043&idx=1&sn=6a322da48d223ef0d91c2087af5ce714&scene=21
- https://www.gitlink.org.cn/dnrops/2024-HW-PocLib
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://avd.aliyun.com/search?q=cnvd&page=6
---

# 北斗主动安全云平台 downloadLogger.action 任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zcC7WIS3thJUwN2KQyUEnagVp0NrNyy6N9qkr6Y8_eVs7vtDa31qmpNSjmLXc9aDg7aAQ69CD3BkSLCRm1oQSL-ZUajAUJwysUn6zj30DEpwvm2eMrKutA4i1bHN9Hvej8z2WbQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：北斗主动安全云平台
- **收录日期**：2024-03-15
- **PoC 状态**：Not yet public

## 描述

通天星 CMSV6 SelectDevAction_loadServerLoggerFile.action 存在任意文件读取漏洞

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/poc/DVB-2023-5140.html
- https://security.zone.ci/vulns/msec/307904.html
- https://blog.csdn.net/weixin_43567873/article/details/137909997
- https://qkl.seebug.org/vuldb/ssvid-99266
- https://stack.chaitin.com/poc/detail/4186
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%80%9A%E5%A4%A9%E6%98%9F/%E9%80%9A%E5%A4%A9%E6%98%9FCMSV6%E8%BD%A6%E8%BD%BD%E8%A7%86%E9%A2%91%E7%9B%91%E6%8E%A7%E5%B9%B3%E5%8F%B0downloadLogger%E6%8E%A5%E5%8F%A3%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://mp.weixin.qq.com/s?__biz=Mzk2NDkwMDg3Nw==&mid=2247484043&idx=1&sn=6a322da48d223ef0d91c2087af5ce714&scene=21
- https://www.gitlink.org.cn/dnrops/2024-HW-PocLib
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://avd.aliyun.com/search?q=cnvd&page=6
