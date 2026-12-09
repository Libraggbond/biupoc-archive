---
title: 蓝凌OA /sys/ui/sys_ui_component/sysUiComponent.do 命令执行漏洞
cve: ''
severity: 高危
type: 命令执行,两高一弱2025
vendor: 蓝凌
product: 蓝凌OA
published: '2025-08-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/M0uyIdkZVYPmi3VF8IAq9DNEuMUsHM1Xk45Y9qn-Nqd7bAUS_syRKI7mFwpjTGWuO8dmdwJwb9h9UmHlpJSa38unK3W7l20h-QFrDmoc5TfAfHfDaQ
references:
- https://www.cnblogs.com/spmonkey/p/17858153.html
- https://github.com/Only-MrLi/POC/blob/main/%E8%93%9D%E5%87%8COAsysUiComponent_%E6%96%87%E4%BB%B6%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_33906495/article/details/135220684
- https://www.clicksun.com.cn/mis/bbs/showapp.asp?id=25945
- https://www.cnblogs.com/cwkiller/p/18957050
- https://stack.chaitin.com/tool/detail/1256
- https://cn-sec.com/archives/2973613.html
- https://www.lmboke.com/archives/lan-ling-oalou-dong-li-yong-zong-jie
- https://cn-sec.com/archives/2986868.html
- https://wiki.tntsec.com/docs/bug/oa/%E8%93%9D%E5%87%8C/%E8%93%9D%E5%87%8CKEP%E5%AD%98%E5%9C%A8%E5%89%8D%E5%8F%B0sysUiComponent.do%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.html
---

# 蓝凌OA /sys/ui/sys_ui_component/sysUiComponent.do 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/M0uyIdkZVYPmi3VF8IAq9DNEuMUsHM1Xk45Y9qn-Nqd7bAUS_syRKI7mFwpjTGWuO8dmdwJwb9h9UmHlpJSa38unK3W7l20h-QFrDmoc5TfAfHfDaQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：命令执行,两高一弱2025
- **影响产品**：蓝凌OA
- **收录日期**：2025-08-29
- **PoC 状态**：Not yet public

## 描述

蓝凌OA系统的/sys/ui/sys_ui_component/sysUiComponent.do接口存在文件移动漏洞，攻击者可通过构造恶意请求后通过/resource/help/km/review/dataxml.jsp执行任意系统命令。该漏洞源于未对用户输入进行严格过滤，导致攻击者可注入操作系统指令，进而控制服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnblogs.com/spmonkey/p/17858153.html
- https://github.com/Only-MrLi/POC/blob/main/%E8%93%9D%E5%87%8COAsysUiComponent_%E6%96%87%E4%BB%B6%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_33906495/article/details/135220684
- https://www.clicksun.com.cn/mis/bbs/showapp.asp?id=25945
- https://www.cnblogs.com/cwkiller/p/18957050
- https://stack.chaitin.com/tool/detail/1256
- https://cn-sec.com/archives/2973613.html
- https://www.lmboke.com/archives/lan-ling-oalou-dong-li-yong-zong-jie
- https://cn-sec.com/archives/2986868.html
- https://wiki.tntsec.com/docs/bug/oa/%E8%93%9D%E5%87%8C/%E8%93%9D%E5%87%8CKEP%E5%AD%98%E5%9C%A8%E5%89%8D%E5%8F%B0sysUiComponent.do%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.html
