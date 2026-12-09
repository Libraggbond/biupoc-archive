---
title: 用友 U8 Cloud /ServiceDispatcherServlet IFileTrans 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: 用友
product: 用友U8 Cloud
published: '2025-10-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ffIdIcxZYEqg5XN64vb6wpx8XYt0yRoLp-ysXuRLqp3-iN9R4_LEiQppVwYtGacCgrf-IwvIHk7U2ND60ljfU_KMqA8f14IOV81z4Zhj8gjRqahlLGHUUR1w5I9WYJc
references:
- https://github.com/hackoadmin/POC2/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3esnserver%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/cwkiller/p/19030876
- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E6%8E%A5%E5%8F%A3ServiceDispatcherServlet%E5%AD%98%E5%9C%A8%E5%8F%8D%E5%BA%8F%E5%88%97%E6%BC%8F%E6%B4%9E.md
- https://stack.chaitin.com/vuldb/detail/ff7df135-8a40-4bd9-87e2-bf586bdf90c1
- https://www.secrss.com/articles/59025
- https://blog.nsfocus.net/u8cloud-servicedispatcher/
- https://zhuanlan.zhihu.com/p/664992281
- https://www.h3c.com/cn/d_202310/1949410_30003_0.htm
---

# 用友 U8 Cloud /ServiceDispatcherServlet IFileTrans 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ffIdIcxZYEqg5XN64vb6wpx8XYt0yRoLp-ysXuRLqp3-iN9R4_LEiQppVwYtGacCgrf-IwvIHk7U2ND60ljfU_KMqA8f14IOV81z4Zhj8gjRqahlLGHUUR1w5I9WYJc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：用友U8 Cloud
- **收录日期**：2025-10-10
- **PoC 状态**：Not yet public

## 描述

用友U8 Cloud是一款面向成长型、创新型企业的云ERP系统，提供企业级云ERP整体解决方案。用友U8Cloud的IFileTrans接口存在文件上传漏洞，由于其上传功能未对上传内容进行严格校验，攻击者可实现任意文件上传并获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/hackoadmin/POC2/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3esnserver%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/cwkiller/p/19030876
- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E6%8E%A5%E5%8F%A3ServiceDispatcherServlet%E5%AD%98%E5%9C%A8%E5%8F%8D%E5%BA%8F%E5%88%97%E6%BC%8F%E6%B4%9E.md
- https://stack.chaitin.com/vuldb/detail/ff7df135-8a40-4bd9-87e2-bf586bdf90c1
- https://www.secrss.com/articles/59025
- https://blog.nsfocus.net/u8cloud-servicedispatcher/
- https://zhuanlan.zhihu.com/p/664992281
- https://www.h3c.com/cn/d_202310/1949410_30003_0.htm
