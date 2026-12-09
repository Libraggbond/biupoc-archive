---
title: 蓝凌EKP /third/im/kk/webparts/getGzhInfo.jsp 服务器端请求伪造漏洞
cve: ''
severity: 高危
type: 服务器端请求伪造
vendor: landray
product: 蓝凌EKP
published: '2025-12-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/kGtuNM--oJasKSlzj5KVdNhKKt1XOms92lzCmdsjE4zElAzK-RXSxnBllgXYW3SNvj6WY3ALmmuj-VRc7hGsY4EsY5GYBOzPgV7PTViOIEBnMKVQBFNad522aQSjr14YJQLwRFsEXg4
references:
- https://github.com/tzwlhack/Vulnerability/blob/main/%E8%93%9D%E5%87%8COA%20%E5%89%8D%E5%8F%B0%20SSRF%20%E5%88%B0%20RCE.md
- https://www.modb.pro/db/154138
- https://jiushill.github.io/posts/980cff8b.html
- https://cloud.tencent.com/developer/article/1937701
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E8%93%9D%E5%87%8COA-custom.jsp-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://cloud.tencent.com/developer/article/2304658
---

# 蓝凌EKP /third/im/kk/webparts/getGzhInfo.jsp 服务器端请求伪造漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/kGtuNM--oJasKSlzj5KVdNhKKt1XOms92lzCmdsjE4zElAzK-RXSxnBllgXYW3SNvj6WY3ALmmuj-VRc7hGsY4EsY5GYBOzPgV7PTViOIEBnMKVQBFNad522aQSjr14YJQLwRFsEXg4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：服务器端请求伪造
- **影响产品**：蓝凌EKP
- **收录日期**：2025-12-12
- **PoC 状态**：Not yet public

## 描述

蓝凌 EKP 系统的/third/im/kk/webparts/getGzhInfo.jsp接口存在服务器端请求伪造（SSRF）漏洞。该接口未对传入的getGzhUrl参数进行严格的输入校验和访问控制，攻击者可通过构造恶意的 URL 地址（如指向内网资源、敏感服务或外部监控域名的地址），触发服务器以自身身份发起请求。服务器会按照攻击者指定的 URL 执行访问操作，导致攻击者可绕过网络边界限制，探测内网拓扑、访问敏感接口、窃取信息，甚至利用服务器作为跳板发起对外攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/tzwlhack/Vulnerability/blob/main/%E8%93%9D%E5%87%8COA%20%E5%89%8D%E5%8F%B0%20SSRF%20%E5%88%B0%20RCE.md
- https://www.modb.pro/db/154138
- https://jiushill.github.io/posts/980cff8b.html
- https://cloud.tencent.com/developer/article/1937701
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E8%93%9D%E5%87%8COA-custom.jsp-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://cloud.tencent.com/developer/article/2304658
