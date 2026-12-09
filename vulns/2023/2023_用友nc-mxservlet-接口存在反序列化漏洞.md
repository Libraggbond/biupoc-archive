---
title: 用友NC MxServlet 接口存在反序列化漏洞
cve: ''
severity: 严重
type: 反序列化漏洞
vendor: 用友
product: 用友NC
published: '2023-01-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/bDwNrOvpRr-iREIJOsQHglEGVtBPiemEpdEz4x1OWtvwuZVw0jmsRyMNyeThsZykbaeR7KRVQyDvJ4GZ32dHoDFAAe-Yg7CJvJXWUA
references:
- https://blog.csdn.net/qq_39573664/article/details/135216549
- https://developer.baidu.com/article/details/2773265
- https://github.com/bmth666/Yongyou-Unserialize-plus
- https://stack.chaitin.com/vuldb/detail?id=591a76df-7c85-4ed7-8f63-5be7548b3bb3
- https://zgao.top/%E7%94%A8%E5%8F%8B%E5%A4%9A%E4%B8%AA%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0%E5%90%88%E9%9B%86/
- https://cn-sec.com/archives/4037099.html
- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3UserAuthenticationServlet%E5%AD%98%E5%9C%A8%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96RCE%E6%BC%8F%E6%B4%9E(XVE-2024-18302).md
---

# 用友NC MxServlet 接口存在反序列化漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/bDwNrOvpRr-iREIJOsQHglEGVtBPiemEpdEz4x1OWtvwuZVw0jmsRyMNyeThsZykbaeR7KRVQyDvJ4GZ32dHoDFAAe-Yg7CJvJXWUA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：反序列化漏洞
- **影响产品**：用友NC
- **收录日期**：2023-01-06
- **PoC 状态**：Not yet public

## 描述

用友 NC nc.bs.framework.mx.MxServlet反序列化

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://blog.csdn.net/qq_39573664/article/details/135216549
- https://developer.baidu.com/article/details/2773265
- https://github.com/bmth666/Yongyou-Unserialize-plus
- https://stack.chaitin.com/vuldb/detail?id=591a76df-7c85-4ed7-8f63-5be7548b3bb3
- https://zgao.top/%E7%94%A8%E5%8F%8B%E5%A4%9A%E4%B8%AA%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0%E5%90%88%E9%9B%86/
- https://cn-sec.com/archives/4037099.html
- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3UserAuthenticationServlet%E5%AD%98%E5%9C%A8%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96RCE%E6%BC%8F%E6%B4%9E(XVE-2024-18302).md
