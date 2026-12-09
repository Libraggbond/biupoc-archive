---
title: 畅捷通T+系统 AccountExtendRuleController接口处存在反序列化漏洞
cve: ''
severity: 严重
type: 反序列化漏洞
vendor: 用友
product: 畅捷通T+系统
published: '2026-08-20 18:34:04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/t8vN6qCCNatbJQv7BnlN_Lt2gQs_2NA6mL0vxeaIHN-JIXui14coLONb0yh8VdXuQa6RpOGbvCLCjnrtkEwIo8YsSTFqqLj_MfaCoqPWjDLPGSsiMB5PZENDxwfuMKiKr5WVJi67yJ5I
references:
- https://buaq.net/go-170239.html
- https://cn-sec.com/archives/2585345.html
- https://cn-sec.com/archives/1845521.html
- https://www.cvedetails.com/cve/CVE-2023-7334/
- https://cn-sec.com/archives/2577116.html
- https://cn-sec.com/archives/2144402.html
- https://www.secrss.com/articles/55576
- https://edudigital123.com/article/18386/
- https://cn-sec.com/archives/2636535.html
- https://cn-sec.com/archives/1801996.html
- https://www.h3c.com/cn/d_202309/1931001_30003_0.htm
- https://blog.csdn.net/weixin_42277564/article/details/137044786
- https://www.freebuf.com/articles/web/381731.html
- https://github.com/admin772/POC/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%E7%95%85%E6%8D%B7%E9%80%9ARRATableController%E5%AD%98%E5%9C%A8%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_34780861/article/details/136921246
- https://www.cnblogs.com/uein/p/17552390.html
- https://cn-sec.com/archives/1833142.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%E7%95%85%E6%8D%B7%E9%80%9ARRATableController%E5%AD%98%E5%9C%A8%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E.md
---

# 畅捷通T+系统 AccountExtendRuleController接口处存在反序列化漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/t8vN6qCCNatbJQv7BnlN_Lt2gQs_2NA6mL0vxeaIHN-JIXui14coLONb0yh8VdXuQa6RpOGbvCLCjnrtkEwIo8YsSTFqqLj_MfaCoqPWjDLPGSsiMB5PZENDxwfuMKiKr5WVJi67yJ5I) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：反序列化漏洞
- **影响产品**：畅捷通T+系统
- **收录日期**：2026-08-20 18:34:04
- **PoC 状态**：Not yet public

## 描述

畅捷通T+系统 AccountExtendRuleController 接口存在反序列化漏洞，由于系统对输入数据的反序列化操作缺乏严格校验，未经身份验证的攻击者可构造恶意请求触发任意代码执行，从而在目标服务器上执行任意系统命令，进一步可导致服务器被控制、业务数据被窃取或恶意程序被植入，对系统的机密性、完整性和可用性造成影响。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://buaq.net/go-170239.html
- https://cn-sec.com/archives/2585345.html
- https://cn-sec.com/archives/1845521.html
- https://www.cvedetails.com/cve/CVE-2023-7334/
- https://cn-sec.com/archives/2577116.html
- https://cn-sec.com/archives/2144402.html
- https://www.secrss.com/articles/55576
- https://edudigital123.com/article/18386/
- https://cn-sec.com/archives/2636535.html
- https://cn-sec.com/archives/1801996.html
- https://www.h3c.com/cn/d_202309/1931001_30003_0.htm
- https://blog.csdn.net/weixin_42277564/article/details/137044786
- https://www.freebuf.com/articles/web/381731.html
- https://github.com/admin772/POC/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%E7%95%85%E6%8D%B7%E9%80%9ARRATableController%E5%AD%98%E5%9C%A8%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_34780861/article/details/136921246
- https://www.cnblogs.com/uein/p/17552390.html
- https://cn-sec.com/archives/1833142.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%E7%95%85%E6%8D%B7%E9%80%9ARRATableController%E5%AD%98%E5%9C%A8%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E.md
