---
title: 通天星CMSV6车载定位监控平台 /edu_security_officer/disable;downloadLogger.action SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入,盲注
vendor: ''
product: 通天星CMS
published: '2025-11-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/mSQarSUJ9kM9T7vCfKSXe66JF1L8BdbiUWbrqdun6jAZBxWa201w2xlVUsUXy3LIIcVrQFx4k8_0g8GlTkGBbFd6GPSvqPemb5SJpaAIlZ91_e5fJt3F5Ap6Mhp_mKQbyMpvXnkuMpSeH_HDiRCZZLLHz3ZoKpb--Wg-yT8ewPkogE5pDgw
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%80%9A%E5%A4%A9%E6%98%9F/%E9%80%9A%E5%A4%A9%E6%98%9FCMSV6%E8%BD%A6%E8%BD%BD%E8%A7%86%E9%A2%91%E7%9B%91%E6%8E%A7%E5%B9%B3%E5%8F%B0disable%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5.md
- https://blog.csdn.net/qq_40550150/article/details/137015766
- https://x.threatbook.com/v5/article?threatInfoID=104505
- https://www.secevery.com/toBugInfo?id=1815214646970458114
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%80%9A%E5%A4%A9%E6%98%9F/%E9%80%9A%E5%A4%A9%E6%98%9FCMSV6%E8%BD%A6%E8%BD%BD%E5%AE%9A%E4%BD%8D%E7%9B%91%E6%8E%A7%E5%B9%B3%E5%8F%B0SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E(XVE-2023-23744).md
- https://blog.csdn.net/weixin_59047731/article/details/140715709
- https://omn.cc/archives/63.html
- https://stack.chaitin.com/vuldb/detail/40f64143-c85f-41a6-9d8d-fa749436c973
- https://cn-sec.com/archives/2994199.html
- https://cn-sec.com/archives/2997444.html
---

# 通天星CMSV6车载定位监控平台 /edu_security_officer/disable;downloadLogger.action SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/mSQarSUJ9kM9T7vCfKSXe66JF1L8BdbiUWbrqdun6jAZBxWa201w2xlVUsUXy3LIIcVrQFx4k8_0g8GlTkGBbFd6GPSvqPemb5SJpaAIlZ91_e5fJt3F5Ap6Mhp_mKQbyMpvXnkuMpSeH_HDiRCZZLLHz3ZoKpb--Wg-yT8ewPkogE5pDgw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入,盲注
- **影响产品**：通天星CMS
- **收录日期**：2025-11-14
- **PoC 状态**：Not yet public

## 描述

通天星CMSV6车载定位监控平台拥有以位置服务、无线3G/4G视频传输、云存储服务为核心的研发团队，专注于为定位、无线视频终端产品提供平台服务，通天星CMSV6产品覆盖车载录像机、单兵录像机、网络监控摄像机、行驶记录仪等产品的视频综合平台。该漏洞是由于通天星CMSV6车载定位监控平台 /edu_security_officer/disable接口处未对用户的输入进行有效的过滤，直接将其拼接进了SQL查询语句中，导致系统出现SQL注入漏洞。该漏洞可配合任意文件读取获取网站绝对路径写入后门文件进行远程代码执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%80%9A%E5%A4%A9%E6%98%9F/%E9%80%9A%E5%A4%A9%E6%98%9FCMSV6%E8%BD%A6%E8%BD%BD%E8%A7%86%E9%A2%91%E7%9B%91%E6%8E%A7%E5%B9%B3%E5%8F%B0disable%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5.md
- https://blog.csdn.net/qq_40550150/article/details/137015766
- https://x.threatbook.com/v5/article?threatInfoID=104505
- https://www.secevery.com/toBugInfo?id=1815214646970458114
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%80%9A%E5%A4%A9%E6%98%9F/%E9%80%9A%E5%A4%A9%E6%98%9FCMSV6%E8%BD%A6%E8%BD%BD%E5%AE%9A%E4%BD%8D%E7%9B%91%E6%8E%A7%E5%B9%B3%E5%8F%B0SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E(XVE-2023-23744).md
- https://blog.csdn.net/weixin_59047731/article/details/140715709
- https://omn.cc/archives/63.html
- https://stack.chaitin.com/vuldb/detail/40f64143-c85f-41a6-9d8d-fa749436c973
- https://cn-sec.com/archives/2994199.html
- https://cn-sec.com/archives/2997444.html
