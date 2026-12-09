---
title: 瑞友天翼应用虚拟化系统 appdel SQL注入漏洞
cve: ''
severity: 中危
type: Injection
vendor: 瑞友天翼
product: 瑞友天翼应用虚拟化系统
published: '2024-06-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/qd0hYNAUmFAyxNWBruJKXEuKA-eCe8RYHEpiRwC4rSEj6stD9U06jr3QXel1q41An-mZ6fFqIU-zkTWXLZKQoBaIYmKnMxMC3XdWlg-CsWxBnOg
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E7%91%9E%E5%8F%8B%E5%A4%A9%E7%BF%BC%E5%BA%94%E7%94%A8%E8%99%9A%E6%8B%9F%E5%8C%96%E7%B3%BB%E7%BB%9F/%E7%91%9E%E5%8F%8B%E5%A4%A9%E7%BF%BC%E5%BA%94%E7%94%A8%E8%99%9A%E6%8B%9F%E5%8C%96%E7%B3%BB%E7%BB%9Fappsave%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://zhuanlan.zhihu.com/p/629454176
- https://drun1baby.top/2024/06/07/%E7%91%9E%E5%8F%8B%E5%A4%A9%E7%BF%BC%E5%BA%94%E7%94%A8%E8%99%9A%E6%8B%9F%E5%8C%96%E7%B3%BB%E7%BB%9F-V7-0-5-1-%E5%A4%9A%E4%B8%AA%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90/
- https://www.cnblogs.com/hetianlab/p/18281128
- https://stack.chaitin.com/techblog/detail/74
- https://avd.aliyun.com/detail?id=AVD-2024-1723009
- https://web.scut.edu.cn/2024/0626/c26042a557668/page.htm
- https://blog.csdn.net/m0_46699477/article/details/138814960
- https://www.h3c.com/cn/d_202305/1844486_30003_0.htm
- https://0xf4n9x.github.io/realor-tianyi-multiple-sqli2rce.html
- https://mp.weixin.qq.com/s?__biz=MzU0MzkzOTYzOQ==&mid=2247489118&idx=1&sn=c3b78ff737cf38a66ad8c66f3e0fa00b&chksm=fb029b06cc751210d3bfc0c421579518cb29cb36b2ab412905017278ce09dc22e48eeb167ebe&scene=58&subscene=0
---

# 瑞友天翼应用虚拟化系统 appdel SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/qd0hYNAUmFAyxNWBruJKXEuKA-eCe8RYHEpiRwC4rSEj6stD9U06jr3QXel1q41An-mZ6fFqIU-zkTWXLZKQoBaIYmKnMxMC3XdWlg-CsWxBnOg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Injection
- **影响产品**：瑞友天翼应用虚拟化系统
- **收录日期**：2024-06-06
- **PoC 状态**：Not yet public

## 描述

瑞友天翼应用虚拟化系统中存在SQL注入漏洞，此漏洞是由于appdel接口未充分验证用户输入的数据所导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E7%91%9E%E5%8F%8B%E5%A4%A9%E7%BF%BC%E5%BA%94%E7%94%A8%E8%99%9A%E6%8B%9F%E5%8C%96%E7%B3%BB%E7%BB%9F/%E7%91%9E%E5%8F%8B%E5%A4%A9%E7%BF%BC%E5%BA%94%E7%94%A8%E8%99%9A%E6%8B%9F%E5%8C%96%E7%B3%BB%E7%BB%9Fappsave%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://zhuanlan.zhihu.com/p/629454176
- https://drun1baby.top/2024/06/07/%E7%91%9E%E5%8F%8B%E5%A4%A9%E7%BF%BC%E5%BA%94%E7%94%A8%E8%99%9A%E6%8B%9F%E5%8C%96%E7%B3%BB%E7%BB%9F-V7-0-5-1-%E5%A4%9A%E4%B8%AA%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90/
- https://www.cnblogs.com/hetianlab/p/18281128
- https://stack.chaitin.com/techblog/detail/74
- https://avd.aliyun.com/detail?id=AVD-2024-1723009
- https://web.scut.edu.cn/2024/0626/c26042a557668/page.htm
- https://blog.csdn.net/m0_46699477/article/details/138814960
- https://www.h3c.com/cn/d_202305/1844486_30003_0.htm
- https://0xf4n9x.github.io/realor-tianyi-multiple-sqli2rce.html
- https://mp.weixin.qq.com/s?__biz=MzU0MzkzOTYzOQ==&mid=2247489118&idx=1&sn=c3b78ff737cf38a66ad8c66f3e0fa00b&chksm=fb029b06cc751210d3bfc0c421579518cb29cb36b2ab412905017278ce09dc22e48eeb167ebe&scene=58&subscene=0
