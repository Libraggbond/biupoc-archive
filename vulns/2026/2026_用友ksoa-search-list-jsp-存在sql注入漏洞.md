---
title: 用友KSOA search_list.jsp 存在sql注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 用友
product: 用友KSOA
published: '2026-05-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/XDxIxv-W6toe63NJ6fg9Ys-_vaz6tppLMddOBK7VaOrR5xeUAeNhfd-QEd5OLFoGw3A4WYPkD3bjqROgEBx9z8bCWFDa_yML6QL9
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%E6%97%B6%E7%A9%BAKSOA%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3PrintZP.jsp%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://zhuanlan.zhihu.com/p/658151338
- https://www.cnblogs.com/pursue-security/p/17775843.html
- https://github.com/Nriver/wy876-POC/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%E6%97%B6%E7%A9%BAKSOA-linkadd.jsp%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://stack.chaitin.com/vuldb/detail/efe7257f-2bd0-4e07-8272-e175064347ad
- https://cn-sec.com/archives/2713840.html
- https://www.ddpoc.com/poc/DVB-2023-4909.html
- https://github.com/zan8in/wy876-POC/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%E6%97%B6%E7%A9%BAKSOA%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3PreviewKPQT.jsp%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://bbs.decoyit.com/thread-587-1-1.html
---

# 用友KSOA search_list.jsp 存在sql注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/XDxIxv-W6toe63NJ6fg9Ys-_vaz6tppLMddOBK7VaOrR5xeUAeNhfd-QEd5OLFoGw3A4WYPkD3bjqROgEBx9z8bCWFDa_yML6QL9) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：用友KSOA
- **收录日期**：2026-05-18
- **PoC 状态**：Not yet public

## 描述

用友KSOA search_list.jsp存在sql注入漏洞，可通过该漏洞获取敏感数据，严重可获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%E6%97%B6%E7%A9%BAKSOA%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3PrintZP.jsp%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://zhuanlan.zhihu.com/p/658151338
- https://www.cnblogs.com/pursue-security/p/17775843.html
- https://github.com/Nriver/wy876-POC/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%E6%97%B6%E7%A9%BAKSOA-linkadd.jsp%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://stack.chaitin.com/vuldb/detail/efe7257f-2bd0-4e07-8272-e175064347ad
- https://cn-sec.com/archives/2713840.html
- https://www.ddpoc.com/poc/DVB-2023-4909.html
- https://github.com/zan8in/wy876-POC/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%E6%97%B6%E7%A9%BAKSOA%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3PreviewKPQT.jsp%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://bbs.decoyit.com/thread-587-1-1.html
