---
title: 用友NCCloud /attachment/uploadChunk 接口存在任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: 用友
product: NC Cloud
published: '2023-10-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/-2jOfu5Q5ewlL-3GghpuHcM1oxlfv3hcr28W-gFvwR-T8XNTPWFy8yqIZHpNKI8MFVx37I7FXBUEa1HPOHDZFW3x5OCdTwz2Eh1lG1esk9mwMCv5XTF7V6ZNSJg88AK7QU_GEr8
references:
- https://www.cnblogs.com/spmonkey/p/18013613
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC-Cloud%20uploadChunk%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/pursue-security/p/17775858.html
- https://cn-sec.com/archives/2910117.html
- https://cn-sec.com/archives/2220744.html
- https://cn-sec.com/archives/2489529.html
- https://blog.csdn.net/jjjj1029056414/article/details/134913441
- https://zhuanlan.zhihu.com/p/2004168087210063567
---

# 用友NCCloud /attachment/uploadChunk 接口存在任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-2jOfu5Q5ewlL-3GghpuHcM1oxlfv3hcr28W-gFvwR-T8XNTPWFy8yqIZHpNKI8MFVx37I7FXBUEa1HPOHDZFW3x5OCdTwz2Eh1lG1esk9mwMCv5XTF7V6ZNSJg88AK7QU_GEr8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：NC Cloud
- **收录日期**：2023-10-17
- **PoC 状态**：Not yet public

## 描述

nc cloud /ncchr/pm/fb/attachment/uploadChunk 存在任意文件上传，攻击者可以获取服务器权限

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnblogs.com/spmonkey/p/18013613
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC-Cloud%20uploadChunk%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/pursue-security/p/17775858.html
- https://cn-sec.com/archives/2910117.html
- https://cn-sec.com/archives/2220744.html
- https://cn-sec.com/archives/2489529.html
- https://blog.csdn.net/jjjj1029056414/article/details/134913441
- https://zhuanlan.zhihu.com/p/2004168087210063567
