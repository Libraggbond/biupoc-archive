---
title: 科荣AIO UtilServlet 远程代码执行漏洞
cve: ''
severity: 中危
type: Code-execution
vendor: ''
product: 科荣AIO
published: '2024-07-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/gPGRaMybaCt0YtXksZtG-zSCON8d30lZXQvo5gtQ22hintRwlzUBKAg33Z5wRqBYt0I3--ar24O5pXutJCEMdot7rZmJm-zTxg
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%A7%91%E8%8D%A3AIO/%E7%A7%91%E8%8D%A3AIO%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3UtilServlet%E5%AD%98%E5%9C%A8%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/xc_214/article/details/142250768
- https://github.com/ztomato/-AIO-UtilServlet
- https://cn-sec.com/archives/3028804.html
- https://blog.csdn.net/m0_73334898/article/details/143018746
- https://gitea.com/Run0nceEx/POC
- https://cn-sec.com/archives/3434637.html
- https://cn-sec.com/archives/tag/%E7%A7%91%E8%8D%A3aio%E6%BC%8F%E6%B4%9E
- https://t.me/s/GithubRedTeam
- https://deded.de/archives/67ac4c68-ae2f-4053-a9a6-33a72e242d5a
- https://zhuanlan.zhihu.com/p/1932214870562047555
---

# 科荣AIO UtilServlet 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gPGRaMybaCt0YtXksZtG-zSCON8d30lZXQvo5gtQ22hintRwlzUBKAg33Z5wRqBYt0I3--ar24O5pXutJCEMdot7rZmJm-zTxg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Code-execution
- **影响产品**：科荣AIO
- **收录日期**：2024-07-18
- **PoC 状态**：Not yet public

## 描述

科荣AIO存在远程代码执行漏洞，此漏洞是UtilServlet接口对用户输入的数据缺乏校验导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%A7%91%E8%8D%A3AIO/%E7%A7%91%E8%8D%A3AIO%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3UtilServlet%E5%AD%98%E5%9C%A8%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/xc_214/article/details/142250768
- https://github.com/ztomato/-AIO-UtilServlet
- https://cn-sec.com/archives/3028804.html
- https://blog.csdn.net/m0_73334898/article/details/143018746
- https://gitea.com/Run0nceEx/POC
- https://cn-sec.com/archives/3434637.html
- https://cn-sec.com/archives/tag/%E7%A7%91%E8%8D%A3aio%E6%BC%8F%E6%B4%9E
- https://t.me/s/GithubRedTeam
- https://deded.de/archives/67ac4c68-ae2f-4053-a9a6-33a72e242d5a
- https://zhuanlan.zhihu.com/p/1932214870562047555
