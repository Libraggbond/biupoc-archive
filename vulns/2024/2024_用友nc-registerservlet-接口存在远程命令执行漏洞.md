---
title: 用友NC /registerServlet 接口存在远程命令执行漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: 用友
product: 用友NC
published: '2024-01-18 10:34:03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/fUgZCocqil7_-5On-xrrIo79ZWsAIY4wt_ClOsBUM7PcKc65jSHWoqzlDezm6Q5c6PFp3WilAoJ0L-C_xQgMUYdFiUB2btys_NakK2SERc7LcE7iI-1_2DM
references:
- https://rivers.chaitin.cn/blog/cq94eap0lnechd24358g
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC%E7%B3%BB%E7%BB%9FregisterServlet%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8JNDI%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-7090.html
- https://cn-sec.com/archives/2739693.html
- https://blog.csdn.net/qq_44905116/article/details/140430079
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E7%94%A8%E5%8F%8B-NC-bsh.servlet.BshServlet-%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://zgao.top/%E7%94%A8%E5%8F%8B%E5%A4%9A%E4%B8%AA%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0%E5%90%88%E9%9B%86/
---

# 用友NC /registerServlet 接口存在远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/fUgZCocqil7_-5On-xrrIo79ZWsAIY4wt_ClOsBUM7PcKc65jSHWoqzlDezm6Q5c6PFp3WilAoJ0L-C_xQgMUYdFiUB2btys_NakK2SERc7LcE7iI-1_2DM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：用友NC
- **收录日期**：2024-01-18 10:34:03
- **PoC 状态**：Not yet public

## 描述

用友 NC Cloud RegisterServlet 存在反序列化代码执行漏洞，攻击者可通过该漏洞在服务器端任意执行代码，写入后门，获取服务器权限，进而控制整个web服务器

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://rivers.chaitin.cn/blog/cq94eap0lnechd24358g
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC%E7%B3%BB%E7%BB%9FregisterServlet%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8JNDI%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-7090.html
- https://cn-sec.com/archives/2739693.html
- https://blog.csdn.net/qq_44905116/article/details/140430079
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E7%94%A8%E5%8F%8B-NC-bsh.servlet.BshServlet-%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://zgao.top/%E7%94%A8%E5%8F%8B%E5%A4%9A%E4%B8%AA%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0%E5%90%88%E9%9B%86/
