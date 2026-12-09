---
title: 畅捷通T+ Save*InfoToFile 任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: 用友
product: 畅捷通T+
published: '2025-07-02 11:18:30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/-xH7WgJIqNzarg9eDpZfuWNR0LeE8jH3jwWwuECkx8OELrRNvIJcBRth0QDQknxThyYEm3pxSDcBMHnsXLVLnAajN3iktmhTDYnSm_-Buw
references:
- https://www.ddpoc.com/DVB-2025-9189.html
- https://cn-sec.com/archives/4217197.html
- https://cn-sec.com/archives/4294684.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/%E7%94%A8%E5%8F%8B-%E7%95%85%E6%8D%B7%E9%80%9AT+-Upload.aspx-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://zhuanlan.zhihu.com/p/622179945
- https://www.cnblogs.com/mr-ryan/p/17769602.html
- https://blog.nsfocus.net/t/
- https://whoopscs.com/posts/cnvd-2022-60632/
- https://www.o2oxy.cn/4104.html
- https://www.cnblogs.com/bmjoker/p/16794685.html
---

# 畅捷通T+ Save*InfoToFile 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-xH7WgJIqNzarg9eDpZfuWNR0LeE8jH3jwWwuECkx8OELrRNvIJcBRth0QDQknxThyYEm3pxSDcBMHnsXLVLnAajN3iktmhTDYnSm_-Buw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：畅捷通T+
- **收录日期**：2025-07-02 11:18:30
- **PoC 状态**：Not yet public

## 描述

文件上传漏洞发生在应用程序允许用户上传文件的功能中，如果上传功能未能正确地验证和限制上传文件的类型和内容，攻击者可能利用此漏洞上传恶意文件，如包含可执行代码的脚本文件，从而在服务器上执行任意命令，控制或破坏系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2025-9189.html
- https://cn-sec.com/archives/4217197.html
- https://cn-sec.com/archives/4294684.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/%E7%94%A8%E5%8F%8B-%E7%95%85%E6%8D%B7%E9%80%9AT+-Upload.aspx-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://zhuanlan.zhihu.com/p/622179945
- https://www.cnblogs.com/mr-ryan/p/17769602.html
- https://blog.nsfocus.net/t/
- https://whoopscs.com/posts/cnvd-2022-60632/
- https://www.o2oxy.cn/4104.html
- https://www.cnblogs.com/bmjoker/p/16794685.html
