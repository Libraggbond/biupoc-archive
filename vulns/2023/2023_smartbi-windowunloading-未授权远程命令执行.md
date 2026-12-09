---
title: Smartbi windowUnloading 未授权远程命令执行
cve: ''
severity: 高危
type: 远程代码执行
vendor: smartbi
product: Smartbi
published: '2023-07-03 14:52:50'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/CVQslNwdJwsne4P5yWy1mL6GplRxLxA2P70a4RceNOBFZhjUg-w7pW7bUPzgMvDlAaXrGrtGtfsl-WsihBWiSPgPHnRiAfXkSvnF3anO
references:
- https://da22le.github.io/smartbi-%E6%9C%AA%E6%8E%88%E6%9D%83%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C/
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/Smartbi-%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://stack.chaitin.com/vuldb/detail/e582e1f7-0bc2-4e27-bf8d-b0dc29b70d45
- https://xie.infoq.cn/article/369290cfa165bedb6b65ea70c
- https://blog.csdn.net/cups107/article/details/132543142
- https://www.secrss.com/articles/58121?app=1
- https://zone.ci/aliyun/ali_nonvd/242737.html
- https://juejin.cn/post/7270394207897583675
- https://cn-sec.com/archives/1854622.html
- https://www.duoweizhe.com/dwz_ldfx/61.html
- https://ddpoc.com/DVB-2023-4671.html
- https://nosec.org/m/share/5070.html
- https://blog.csdn.net/cups107/article/details/132455268
- https://qkl.seebug.org/vuldb/ssvid-99748
- https://cn-sec.com/archives/2982723.html
- https://zhi.oscs1024.com/4976.html
- https://zhuanlan.zhihu.com/p/656078515
- https://stack.chaitin.com/techblog/detail/122
- https://qkl.seebug.org/vuldb/ssvid-99716
- https://github.com/Threekiii/Awesome-POC/blob/master/Web%E5%BA%94%E7%94%A8%E6%BC%8F%E6%B4%9E/Smartbi%20%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
---

# Smartbi windowUnloading 未授权远程命令执行

> 数据来源：[BiuPoC](https://poc.biu.life/ti/CVQslNwdJwsne4P5yWy1mL6GplRxLxA2P70a4RceNOBFZhjUg-w7pW7bUPzgMvDlAaXrGrtGtfsl-WsihBWiSPgPHnRiAfXkSvnF3anO) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：Smartbi
- **收录日期**：2023-07-03 14:52:50
- **PoC 状态**：Not yet public

## 描述

Smarbi 是由思迈特软件开发的一款企业级商业智能和大数据分析平台，满足用户在企业级报表、数据可视化分析、自助分析平台、数据挖掘建模、AI智能分析等大数据分析需求。致力于打造产品销售、产品整合、产品应用的生态系统，与上下游厂商、专业实施伙伴和销售渠道伙伴共同为最终用户服务，通过Smartbi应用商店（BI+行业应用）为客户提供场景化、行业化数据分析应用。由于 Smartbi windowUnloading 存在鉴权绕过，导致远程未授权攻击者仍可能通过 windowUnloading 参数绕过身份认证，进一步结合后台接口利用可实现远程代码执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://da22le.github.io/smartbi-%E6%9C%AA%E6%8E%88%E6%9D%83%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C/
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/Smartbi-%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://stack.chaitin.com/vuldb/detail/e582e1f7-0bc2-4e27-bf8d-b0dc29b70d45
- https://xie.infoq.cn/article/369290cfa165bedb6b65ea70c
- https://blog.csdn.net/cups107/article/details/132543142
- https://www.secrss.com/articles/58121?app=1
- https://zone.ci/aliyun/ali_nonvd/242737.html
- https://juejin.cn/post/7270394207897583675
- https://cn-sec.com/archives/1854622.html
- https://www.duoweizhe.com/dwz_ldfx/61.html
- https://ddpoc.com/DVB-2023-4671.html
- https://nosec.org/m/share/5070.html
- https://blog.csdn.net/cups107/article/details/132455268
- https://qkl.seebug.org/vuldb/ssvid-99748
- https://cn-sec.com/archives/2982723.html
- https://zhi.oscs1024.com/4976.html
- https://zhuanlan.zhihu.com/p/656078515
- https://stack.chaitin.com/techblog/detail/122
- https://qkl.seebug.org/vuldb/ssvid-99716
- https://github.com/Threekiii/Awesome-POC/blob/master/Web%E5%BA%94%E7%94%A8%E6%BC%8F%E6%B4%9E/Smartbi%20%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
