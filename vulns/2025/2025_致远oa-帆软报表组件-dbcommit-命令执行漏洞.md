---
title: 致远OA-帆软报表组件 dbcommit 命令执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: 帆软
product: 帆软FineReport报表
published: '2025-07-25 14:11:12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/e_Ti-cVa9Xw7TqL3p8wxCjs22Xk4-8qvyHfr1GEj_-nqtaflFGXY_JzOmdVu_VR6Mfo90CPdrZgJdtC82XciQCkFFBdRaziqQpgWr5wVyoNRhA
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E8%87%B4%E8%BF%9COA-%E5%B8%86%E8%BD%AF%E7%BB%84%E4%BB%B6-ReportServer-%E7%9B%AE%E5%BD%95%E9%81%8D%E5%8E%86%E6%BC%8F%E6%B4%9E.md
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E5%B8%86%E8%BD%AF%E6%8A%A5%E8%A1%A8-channel-%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://www.lmboke.com/archives/fan-ruan-view-reportserver-yuan-cheng-dai-ma-zhi-xing-lou-dong
- https://help.fanruan.com/finereport/doc-view-4833.html
- https://leeyuxun.github.io/%E8%87%B4%E8%BF%9COA%E6%BC%8F%E6%B4%9E%E9%9B%86%E5%90%88.html
- https://www.cnblogs.com/cwkiller/p/18999458
- https://blog.csdn.net/weixin_35688430/article/details/119781887
---

# 致远OA-帆软报表组件 dbcommit 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/e_Ti-cVa9Xw7TqL3p8wxCjs22Xk4-8qvyHfr1GEj_-nqtaflFGXY_JzOmdVu_VR6Mfo90CPdrZgJdtC82XciQCkFFBdRaziqQpgWr5wVyoNRhA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：帆软FineReport报表
- **收录日期**：2025-07-25 14:11:12
- **PoC 状态**：Not yet public

## 描述

远程代码执行漏洞是指攻击者通过某些漏洞在服务器上执行任意代码，这通常是由于应用程序对外部输入的验证不足或处理不当造成的。攻击者可以利用这个漏洞上传恶意代码或直接通过HTTP请求发送恶意代码，从而控制服务器，进行包括数据窃取、网站篡改、服务器资源滥用等在内的多种恶意行为。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E8%87%B4%E8%BF%9COA-%E5%B8%86%E8%BD%AF%E7%BB%84%E4%BB%B6-ReportServer-%E7%9B%AE%E5%BD%95%E9%81%8D%E5%8E%86%E6%BC%8F%E6%B4%9E.md
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E5%B8%86%E8%BD%AF%E6%8A%A5%E8%A1%A8-channel-%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://www.lmboke.com/archives/fan-ruan-view-reportserver-yuan-cheng-dai-ma-zhi-xing-lou-dong
- https://help.fanruan.com/finereport/doc-view-4833.html
- https://leeyuxun.github.io/%E8%87%B4%E8%BF%9COA%E6%BC%8F%E6%B4%9E%E9%9B%86%E5%90%88.html
- https://www.cnblogs.com/cwkiller/p/18999458
- https://blog.csdn.net/weixin_35688430/article/details/119781887
