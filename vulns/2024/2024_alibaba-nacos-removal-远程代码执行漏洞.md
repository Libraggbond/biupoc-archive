---
title: Alibaba Nacos removal 远程代码执行漏洞
cve: ''
severity: 高危
type: Code-execution
vendor: alibaba
product: Alibaba Nacos
published: '2024-07-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/zo9IyqS9Nxm8zLkgChR_gcAS6Ho3GDJv4NdiyVp_K30K1bMrWxYMKeRo-VBnrV4l1Gjg5P2zmnh6xwgcQqvQVxQ7MKxAxVt4NA
references:
- https://github.com/adysec/POC/blob/main/wpoc/Nacos/Nacos%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- http://smallfox233.github.io/%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0/Alibaba%20Nacos/Nacos%20removal%20SQL%E6%B3%A8%E5%85%A52024/
- https://nic.yangtzeu.edu.cn/info/1012/1701.htm
- https://rivers.chaitin.cn/blog/cqdntp10lnee0vjd5ckg
- https://blog.takake.com/posts/23196/
- https://zhuanlan.zhihu.com/p/719081738
- https://www.secrss.com/articles/68276
- https://developer.aliyun.com/ask/682247
- https://x.threatbook.com/v5/article?threatInfoID=116268
- https://cloud.tencent.com/developer/article/2438108
- https://blog.csdn.net/baidu_25299117/article/details/140476392
- https://www.cnblogs.com/spmonkey/p/18304811
- https://www.cnblogs.com/gobybot/p/18306634
- https://bbs.chaitin.cn/topic/2531
- https://wlaq.dlut.edu.cn/info/1095/5094.htm
---

# Alibaba Nacos removal 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zo9IyqS9Nxm8zLkgChR_gcAS6Ho3GDJv4NdiyVp_K30K1bMrWxYMKeRo-VBnrV4l1Gjg5P2zmnh6xwgcQqvQVxQ7MKxAxVt4NA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Code-execution
- **影响产品**：Alibaba Nacos
- **收录日期**：2024-07-18
- **PoC 状态**：Not yet public

## 描述

阿里巴巴 Nacos 存在远程代码执行漏洞，此漏洞是程序对用户输入removal接口的数据缺乏校验导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/Nacos/Nacos%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- http://smallfox233.github.io/%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0/Alibaba%20Nacos/Nacos%20removal%20SQL%E6%B3%A8%E5%85%A52024/
- https://nic.yangtzeu.edu.cn/info/1012/1701.htm
- https://rivers.chaitin.cn/blog/cqdntp10lnee0vjd5ckg
- https://blog.takake.com/posts/23196/
- https://zhuanlan.zhihu.com/p/719081738
- https://www.secrss.com/articles/68276
- https://developer.aliyun.com/ask/682247
- https://x.threatbook.com/v5/article?threatInfoID=116268
- https://cloud.tencent.com/developer/article/2438108
- https://blog.csdn.net/baidu_25299117/article/details/140476392
- https://www.cnblogs.com/spmonkey/p/18304811
- https://www.cnblogs.com/gobybot/p/18306634
- https://bbs.chaitin.cn/topic/2531
- https://wlaq.dlut.edu.cn/info/1095/5094.htm
