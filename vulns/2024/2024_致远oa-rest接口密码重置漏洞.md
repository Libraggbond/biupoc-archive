---
title: 致远OA Rest接口密码重置漏洞
cve: ''
severity: 中危
type: Other
vendor: 致远
product: 致远OA
published: '2024-03-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/xiHxF2hHp5u9NHwIIs_-zU3EHrmH1K4IxYVMubGFseN64qrC5lx3iWr8j8ZpDcbYeKZfrkjOHaSEbql27BOzWw
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E8%87%B4%E8%BF%9COA/%E8%87%B4%E8%BF%9COA-ucpcLogin%E5%AF%86%E7%A0%81%E9%87%8D%E7%BD%AE%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/fuchangjiang/p/17699582.html
- https://blog.csdn.net/qq_39342001/article/details/137350007
- https://netc.shcmusic.edu.cn/2023/0911/c1811a48785/page.htm
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/%E8%87%B4%E8%BF%9Coa/%E8%87%B4%E8%BF%9COA%20A8%20%E4%BB%BB%E6%84%8F%E7%94%A8%E6%88%B7%E5%AF%86%E7%A0%81%E4%BF%AE%E6%94%B9%E6%BC%8F%E6%B4%9E/
- https://github.com/AboSteam/POPC/blob/main/%E8%87%B4%E8%BF%9COA%E5%89%8D%E5%8F%B0%E4%BB%BB%E6%84%8F%E7%94%A8%E6%88%B7%E5%AF%86%E7%A0%81%E4%BF%AE%E6%94%B9%E6%BC%8F%E6%B4%9E.md
- https://stack.chaitin.com/vuldb/detail/6eec0895-432a-471a-9f70-ceb3cc9bb6ff
- https://cn-sec.com/archives/2616530.html
- https://zhuanlan.zhihu.com/p/656081347
- https://www.ha.edu.cn/upload/202309/13/202309131001280437.pdf
---

# 致远OA Rest接口密码重置漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/xiHxF2hHp5u9NHwIIs_-zU3EHrmH1K4IxYVMubGFseN64qrC5lx3iWr8j8ZpDcbYeKZfrkjOHaSEbql27BOzWw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Other
- **影响产品**：致远OA
- **收录日期**：2024-03-29
- **PoC 状态**：Not yet public

## 描述

致远OA存在远程代码执行漏洞，此漏洞是程序对用户输入的以/seeyon/rest/orgMember/开头的URL数据校验不充分导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E8%87%B4%E8%BF%9COA/%E8%87%B4%E8%BF%9COA-ucpcLogin%E5%AF%86%E7%A0%81%E9%87%8D%E7%BD%AE%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/fuchangjiang/p/17699582.html
- https://blog.csdn.net/qq_39342001/article/details/137350007
- https://netc.shcmusic.edu.cn/2023/0911/c1811a48785/page.htm
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/%E8%87%B4%E8%BF%9Coa/%E8%87%B4%E8%BF%9COA%20A8%20%E4%BB%BB%E6%84%8F%E7%94%A8%E6%88%B7%E5%AF%86%E7%A0%81%E4%BF%AE%E6%94%B9%E6%BC%8F%E6%B4%9E/
- https://github.com/AboSteam/POPC/blob/main/%E8%87%B4%E8%BF%9COA%E5%89%8D%E5%8F%B0%E4%BB%BB%E6%84%8F%E7%94%A8%E6%88%B7%E5%AF%86%E7%A0%81%E4%BF%AE%E6%94%B9%E6%BC%8F%E6%B4%9E.md
- https://stack.chaitin.com/vuldb/detail/6eec0895-432a-471a-9f70-ceb3cc9bb6ff
- https://cn-sec.com/archives/2616530.html
- https://zhuanlan.zhihu.com/p/656081347
- https://www.ha.edu.cn/upload/202309/13/202309131001280437.pdf
