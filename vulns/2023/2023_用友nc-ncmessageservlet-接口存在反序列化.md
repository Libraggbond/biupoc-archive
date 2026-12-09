---
title: 用友NC NCMessageServlet 接口存在反序列化
cve: ''
severity: 严重
type: 反序列化漏洞
vendor: 用友
product: 用友NC
published: '2023-02-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ITPJGDnXwXKW6bwzayigQZ7GxmmD3lS4kXmAMHm_BEpAR0gtMRr50wIUoIxRmCDf7_M9D0BGdh-4bJ03ju1n4gLJNDtgNRjKIw67
references:
- https://stack.chaitin.com/vuldb/detail?id=591a76df-7c85-4ed7-8f63-5be7548b3bb3
- https://cn-sec.com/archives/4037099.html
- https://www.cnblogs.com/yysfa/p/17413990.html
- https://rivers.chaitin.cn/vuldb/591a76df-7c85-4ed7-8f63-5be7548b3bb3
- http://7dian.us/cves/14f99819.html
- https://zone.ci/aliyun/ali_nonvd/243550.html
- https://jeyiuwai.pages.dev/posts/nc6.5-ncmessageservlet-%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96/
- https://avd.aliyun.com/detail?id=AVD-2023-1659050
- https://github.com/bmth666/Yongyou-Unserialize-plus
- https://blog.nsfocus.net/nc/
---

# 用友NC NCMessageServlet 接口存在反序列化

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ITPJGDnXwXKW6bwzayigQZ7GxmmD3lS4kXmAMHm_BEpAR0gtMRr50wIUoIxRmCDf7_M9D0BGdh-4bJ03ju1n4gLJNDtgNRjKIw67) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：反序列化漏洞
- **影响产品**：用友NC
- **收录日期**：2023-02-02
- **PoC 状态**：Not yet public

## 描述

用友NC存在 NCMessageServlet反序列漏洞，影响版本：<=NC6.5

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail?id=591a76df-7c85-4ed7-8f63-5be7548b3bb3
- https://cn-sec.com/archives/4037099.html
- https://www.cnblogs.com/yysfa/p/17413990.html
- https://rivers.chaitin.cn/vuldb/591a76df-7c85-4ed7-8f63-5be7548b3bb3
- http://7dian.us/cves/14f99819.html
- https://zone.ci/aliyun/ali_nonvd/243550.html
- https://jeyiuwai.pages.dev/posts/nc6.5-ncmessageservlet-%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96/
- https://avd.aliyun.com/detail?id=AVD-2023-1659050
- https://github.com/bmth666/Yongyou-Unserialize-plus
- https://blog.nsfocus.net/nc/
