---
title: Cookie Information反射型跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: ''
product: Cookie Information
published: '2024-02-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/1Cuk9-CnSFd8Xu95yotUtkSgb84dGO1QeCqV6xs3M42RLk8GU-Hy9W7028DMYaVXmnHEQfkZPFhzRHN1FPgWoKcbeiHl2NyH
references:
- https://www.cloudflare.com/zh-cn/learning/security/threats/cross-site-scripting/
- https://info.support.huawei.com/info-finder/encyclopedia/zh/%E8%B7%A8%E7%AB%99%E8%84%9A%E6%9C%AC%E5%87%BB%E6%96%97.html
- https://blog.csdn.net/2301_77091612/article/details/147613266
- https://pdf.hanspub.org/CSA20210100000_49066057.pdf
- https://www.reddit.com/r/bugbounty/comments/1ifyid9/how_to_exploit_reflected_xss_via_cookie_value/?tl=zh-hans
- https://edu.51cto.com/article/note/24481.html
- https://vulwiki.readthedocs.io/zh_CN/latest/web/xss/
- https://zhuanlan.zhihu.com/p/397940947
- https://cloud.tencent.com/developer/article/2519250
- https://www.cnblogs.com/Hekeats-L/p/16927573.html
---

# Cookie Information反射型跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1Cuk9-CnSFd8Xu95yotUtkSgb84dGO1QeCqV6xs3M42RLk8GU-Hy9W7028DMYaVXmnHEQfkZPFhzRHN1FPgWoKcbeiHl2NyH) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：Cookie Information
- **收录日期**：2024-02-22
- **PoC 状态**：Not yet public

## 描述

Cookie Information存在反射型XSS漏洞，此漏洞是由于缺乏验证导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cloudflare.com/zh-cn/learning/security/threats/cross-site-scripting/
- https://info.support.huawei.com/info-finder/encyclopedia/zh/%E8%B7%A8%E7%AB%99%E8%84%9A%E6%9C%AC%E5%87%BB%E6%96%97.html
- https://blog.csdn.net/2301_77091612/article/details/147613266
- https://pdf.hanspub.org/CSA20210100000_49066057.pdf
- https://www.reddit.com/r/bugbounty/comments/1ifyid9/how_to_exploit_reflected_xss_via_cookie_value/?tl=zh-hans
- https://edu.51cto.com/article/note/24481.html
- https://vulwiki.readthedocs.io/zh_CN/latest/web/xss/
- https://zhuanlan.zhihu.com/p/397940947
- https://cloud.tencent.com/developer/article/2519250
- https://www.cnblogs.com/Hekeats-L/p/16927573.html
