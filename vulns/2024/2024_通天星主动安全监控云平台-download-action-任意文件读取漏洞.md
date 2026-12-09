---
title: 通天星主动安全监控云平台 downLoad.action 任意文件读取漏洞
cve: ''
severity: 高危
type: Info-Disclosure
vendor: ''
product: 通天星主动安全监控云平台
published: '2024-07-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/MTKNmmCQlm1fSZYwxb_2cmr45K871EUI2JglZleVU92MhQQqOJLVdLCw3cDrHTNYioc_j9KVKckwEZjIn4uaQBFsSX606s1MVzFfQ5nJAg_twPSEnfGsy_GII2WKucfkWZ9m-YcrVg8
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%80%9A%E5%A4%A9%E6%98%9F/%E9%B8%BF%E8%BF%90(%E9%80%9A%E5%A4%A9%E6%98%9FCMSV6%E8%BD%A6%E8%BD%BD)%E4%B8%BB%E5%8A%A8%E5%AE%89%E5%85%A8%E7%9B%91%E6%8E%A7%E4%BA%91%E5%B9%B3%E5%8F%B0%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_36334672/article/details/136450213
- https://y4tacker.github.io/2024/05/18/year/2024/5/%E6%B5%85%E6%9E%90%E9%80%9A%E5%A4%A9%E6%98%9FCMSV6%E8%BD%A6%E8%BD%BD%E5%AE%9A%E4%BD%8D%E7%9B%91%E6%8E%A7%E5%B9%B3%E5%8F%B0%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E/
- https://www.ddpoc.com/DVB-2024-6232.html
- https://zhuanlan.zhihu.com/p/4249525215
- https://stack.chaitin.com/vuldb/detail/9d1ddd75-8817-4132-9b10-e1f39fc2768a
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%80%9A%E5%A4%A9%E6%98%9F/%E9%80%9A%E5%A4%A9%E6%98%9FCMSV6%E8%BD%A6%E8%BD%BD%E8%A7%86%E9%A2%91%E7%9B%91%E6%8E%A7%E5%B9%B3%E5%8F%B0downloadLogger%E6%8E%A5%E5%8F%A3%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- http://16hangbo.com/jsrz/956.html
- https://cn-sec.com/archives/2608299.html
- https://xway.cn/bug/vulnerability.php?id=156&page=2
- https://www.cnvd.org.cn/flaw/show/CNVD-2026-06649
---

# 通天星主动安全监控云平台 downLoad.action 任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/MTKNmmCQlm1fSZYwxb_2cmr45K871EUI2JglZleVU92MhQQqOJLVdLCw3cDrHTNYioc_j9KVKckwEZjIn4uaQBFsSX606s1MVzFfQ5nJAg_twPSEnfGsy_GII2WKucfkWZ9m-YcrVg8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Info-Disclosure
- **影响产品**：通天星主动安全监控云平台
- **收录日期**：2024-07-27
- **PoC 状态**：Not yet public

## 描述

通天星主动安全监控云平台存在任意文件读取漏洞，该漏洞是由于*downLoad.action接口对用户发送的请求验证不当导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%80%9A%E5%A4%A9%E6%98%9F/%E9%B8%BF%E8%BF%90(%E9%80%9A%E5%A4%A9%E6%98%9FCMSV6%E8%BD%A6%E8%BD%BD)%E4%B8%BB%E5%8A%A8%E5%AE%89%E5%85%A8%E7%9B%91%E6%8E%A7%E4%BA%91%E5%B9%B3%E5%8F%B0%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_36334672/article/details/136450213
- https://y4tacker.github.io/2024/05/18/year/2024/5/%E6%B5%85%E6%9E%90%E9%80%9A%E5%A4%A9%E6%98%9FCMSV6%E8%BD%A6%E8%BD%BD%E5%AE%9A%E4%BD%8D%E7%9B%91%E6%8E%A7%E5%B9%B3%E5%8F%B0%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E/
- https://www.ddpoc.com/DVB-2024-6232.html
- https://zhuanlan.zhihu.com/p/4249525215
- https://stack.chaitin.com/vuldb/detail/9d1ddd75-8817-4132-9b10-e1f39fc2768a
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%80%9A%E5%A4%A9%E6%98%9F/%E9%80%9A%E5%A4%A9%E6%98%9FCMSV6%E8%BD%A6%E8%BD%BD%E8%A7%86%E9%A2%91%E7%9B%91%E6%8E%A7%E5%B9%B3%E5%8F%B0downloadLogger%E6%8E%A5%E5%8F%A3%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- http://16hangbo.com/jsrz/956.html
- https://cn-sec.com/archives/2608299.html
- https://xway.cn/bug/vulnerability.php?id=156&page=2
- https://www.cnvd.org.cn/flaw/show/CNVD-2026-06649
