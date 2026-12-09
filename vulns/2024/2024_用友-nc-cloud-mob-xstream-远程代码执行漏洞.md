---
title: 用友 NC Cloud mob xstream 远程代码执行漏洞
cve: ''
severity: 高危
type: 远程代码执行
vendor: 用友
product: 用友NC
published: '2024-05-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/O_6yHmTTD6couBqCXe3uGfPxxG0M1BWXsTiqZGhAJz25cA5KWCB5X0TyNB4edNUjABvUOLcQ-KUKHEJypO_yHIXU7LQJg5ArjEcj2EBhPA
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E7%94%A8%E5%8F%8B-NC-Cloud-%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E-CNVD-C-2023-76801.md
- https://zhuanlan.zhihu.com/p/647100945
- https://qkl.seebug.org/vuldb/ssvid-99729
- https://zhuanlan.zhihu.com/p/645520783
- https://cn-sec.com/archives/1951004.html
- https://github.com/izj007/wechat/blob/main/articles/%5B%E6%9C%88%E8%90%BD%E5%AE%89%E5%85%A8%5D-2023-7-20-0day%EF%BC%81%EF%BC%81%EF%BC%81%E7%94%A8%E5%8F%8B-NC-Cloud%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%EF%BC%88%E5%85%A8%E7%89%88%E6%9C%AC%E9%80%9A%E6%9D%80%EF%BC%89.md
- https://blog.nsfocus.net/nc/
- https://download.sangfor.com.cn/c1d9085a62c44f6498c2b7a0043f2787.pdf
---

# 用友 NC Cloud mob xstream 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/O_6yHmTTD6couBqCXe3uGfPxxG0M1BWXsTiqZGhAJz25cA5KWCB5X0TyNB4edNUjABvUOLcQ-KUKHEJypO_yHIXU7LQJg5ArjEcj2EBhPA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：用友NC
- **收录日期**：2024-05-15
- **PoC 状态**：Not yet public

## 描述

用友NC Cloud系统的mob xstream命令执行漏洞，通过非法调用mob模块接口篡改请求内容触发xstream反序列化命令执行漏洞，从而上传webshell实现控制服务器，远程执行任意命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E7%94%A8%E5%8F%8B-NC-Cloud-%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E-CNVD-C-2023-76801.md
- https://zhuanlan.zhihu.com/p/647100945
- https://qkl.seebug.org/vuldb/ssvid-99729
- https://zhuanlan.zhihu.com/p/645520783
- https://cn-sec.com/archives/1951004.html
- https://github.com/izj007/wechat/blob/main/articles/%5B%E6%9C%88%E8%90%BD%E5%AE%89%E5%85%A8%5D-2023-7-20-0day%EF%BC%81%EF%BC%81%EF%BC%81%E7%94%A8%E5%8F%8B-NC-Cloud%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%EF%BC%88%E5%85%A8%E7%89%88%E6%9C%AC%E9%80%9A%E6%9D%80%EF%BC%89.md
- https://blog.nsfocus.net/nc/
- https://download.sangfor.com.cn/c1d9085a62c44f6498c2b7a0043f2787.pdf
