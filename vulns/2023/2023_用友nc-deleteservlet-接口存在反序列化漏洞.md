---
title: 用友NC DeleteServlet 接口存在反序列化漏洞
cve: ''
severity: 严重
type: 反序列化漏洞
vendor: 用友
product: 用友NC
published: '2023-01-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/RlmhAGDBcN7DjTgajCiVUQwuitLEc9Jdk_jhISyE0Fh3m_f7Q9Myf3mfhm0icSqNoZpFsjLw43cfO-j1F1nsgy9rEGEdn7-zHeVvp9g
references:
- https://github.com/bmth666/Yongyou-Unserialize-plus
- https://www.cnblogs.com/pursue-security/p/archive/2023/10/28
- https://ddpoc.com/DVB-2024-8288.html
- https://github.com/wafinfo/NCTOOls
- https://cn-sec.com/archives/3004152.html
- https://lfysec.top/2021/09/10/%E7%94%A8%E5%8F%8BNC%E6%8C%96%E6%8E%98%E7%AC%94%E8%AE%B0/
- https://zgao.top/%E7%94%A8%E5%8F%8B%E5%A4%9A%E4%B8%AA%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0%E5%90%88%E9%9B%86/
---

# 用友NC DeleteServlet 接口存在反序列化漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/RlmhAGDBcN7DjTgajCiVUQwuitLEc9Jdk_jhISyE0Fh3m_f7Q9Myf3mfhm0icSqNoZpFsjLw43cfO-j1F1nsgy9rEGEdn7-zHeVvp9g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：反序列化漏洞
- **影响产品**：用友NC
- **收录日期**：2023-01-06
- **PoC 状态**：Not yet public

## 描述

用友 NC nc.document.pub.fileSystem.servlet.DeleteServlet反序列化

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/bmth666/Yongyou-Unserialize-plus
- https://www.cnblogs.com/pursue-security/p/archive/2023/10/28
- https://ddpoc.com/DVB-2024-8288.html
- https://github.com/wafinfo/NCTOOls
- https://cn-sec.com/archives/3004152.html
- https://lfysec.top/2021/09/10/%E7%94%A8%E5%8F%8BNC%E6%8C%96%E6%8E%98%E7%AC%94%E8%AE%B0/
- https://zgao.top/%E7%94%A8%E5%8F%8B%E5%A4%9A%E4%B8%AA%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0%E5%90%88%E9%9B%86/
