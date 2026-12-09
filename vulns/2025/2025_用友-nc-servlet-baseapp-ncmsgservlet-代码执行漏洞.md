---
title: 用友 NC /servlet/~baseapp/ncmsgservlet 代码执行漏洞
cve: ''
severity: 严重
type: 代码执行
vendor: 用友
product: 用友NC
published: '2025-04-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/WfMSHRRLQE4Ze2Irh-5tsbKLk1GCnLhUdAAlCQ_GcLJfVu0R0-y03qf568Zi8h6HfmipVp8uOnyISxbE87VIgcl5KDTu-2IccISdqikUtEU
references:
- https://stack.chaitin.com/vuldb/detail?id=591a76df-7c85-4ed7-8f63-5be7548b3bb3
- https://cn-sec.com/archives/4037099.html
- https://cn-sec.com/archives/3885822.html
- https://jeyiuwai.pages.dev/posts/nc6.5-ncmessageservlet-%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96/
- https://github.com/wafinfo/NCTOOls
- https://github.com/j2ekim/YonyouNC_Tip
- https://rivers.chaitin.cn/vuldb/591a76df-7c85-4ed7-8f63-5be7548b3bb3
---

# 用友 NC /servlet/~baseapp/ncmsgservlet 代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/WfMSHRRLQE4Ze2Irh-5tsbKLk1GCnLhUdAAlCQ_GcLJfVu0R0-y03qf568Zi8h6HfmipVp8uOnyISxbE87VIgcl5KDTu-2IccISdqikUtEU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：代码执行
- **影响产品**：用友NC
- **收录日期**：2025-04-01
- **PoC 状态**：Not yet public

## 描述

用友 NC 是一种商业级的企业资源规划云平台，为企业提供全面的管理解决方案，包括财务管理、采购管理、销售管理、人力资源管理等功能，实现企业的数字化转型和业务流程优化。用友 NC 存在反序列化代码执行漏洞，攻击者可通过该漏洞在服务器端任意执行代码，写入后门，获取服务器权限，进而控制整个 web 服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail?id=591a76df-7c85-4ed7-8f63-5be7548b3bb3
- https://cn-sec.com/archives/4037099.html
- https://cn-sec.com/archives/3885822.html
- https://jeyiuwai.pages.dev/posts/nc6.5-ncmessageservlet-%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96/
- https://github.com/wafinfo/NCTOOls
- https://github.com/j2ekim/YonyouNC_Tip
- https://rivers.chaitin.cn/vuldb/591a76df-7c85-4ed7-8f63-5be7548b3bb3
