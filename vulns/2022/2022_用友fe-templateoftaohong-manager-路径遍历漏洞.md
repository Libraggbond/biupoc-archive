---
title: 用友FE templateOfTaohong_manager 路径遍历漏洞
cve: ''
severity: 中危
type: 路径遍历
vendor: 用友
product: 用友FE
published: '2022-09-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/_gOLdFOgmwhwCtYEr1ULaSdV_fzEoKaHwj2Nhh40RHekCHsAhMwfBEKGbmGZMscrVWMahMCB_UWCWAjakbmpY6nCxuKBlqMGA-vAo73QQJU
references:
- https://www.cnblogs.com/pursue-security/p/17684989.html
- https://peiqi.wgpsec.org/wiki/oa/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%20FE%E5%8D%8F%E4%BD%9C%E5%8A%9E%E5%85%AC%E5%B9%B3%E5%8F%B0%20templateOfTaohong_manager.jsp%20%E7%9B%AE%E5%BD%95%E9%81%8D%E5%8E%86%E6%BC%8F%E6%B4%9E.html
- https://www.saury.net/1253.html
- https://www.ddpoc.com/DVB-2024-6870.html
- https://github.com/li8u99/yonyou_exp_plus
- https://github.com/ahisec/nuclei-tps/blob/main/http/vulnerabilities/yonyou/yonyou-fe-templateOfTaohong_manager-traversal.yaml
- https://github.com/MY0723/2022-Hvv-POC/blob/main/%E7%94%A8%E5%8F%8BFE%E5%8D%8F%E4%BD%9C%E5%8A%9E%E5%85%AC%E5%B9%B3%E5%8F%B0templateOfTaohong_manager.jsp%E7%9B%AE%E5%BD%95%E9%81%8D%E5%8E%86.md
- http://bbs.decoyit.com/forum.php?mod=viewthread&tid=218&page=1&mobile=1
- https://cn-sec.com/archives/1878574.html
- https://github.com/novysodope/fupo_for_yonyou
---

# 用友FE templateOfTaohong_manager 路径遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_gOLdFOgmwhwCtYEr1ULaSdV_fzEoKaHwj2Nhh40RHekCHsAhMwfBEKGbmGZMscrVWMahMCB_UWCWAjakbmpY6nCxuKBlqMGA-vAo73QQJU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：路径遍历
- **影响产品**：用友FE
- **收录日期**：2022-09-09
- **PoC 状态**：Not yet public

## 描述

用友 FE协作办公平台 templateOfTaohong_manager.jsp文件存在目录遍历漏洞，通过漏洞攻击者可以获取目录文件等信息，导致进一步攻击

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnblogs.com/pursue-security/p/17684989.html
- https://peiqi.wgpsec.org/wiki/oa/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%20FE%E5%8D%8F%E4%BD%9C%E5%8A%9E%E5%85%AC%E5%B9%B3%E5%8F%B0%20templateOfTaohong_manager.jsp%20%E7%9B%AE%E5%BD%95%E9%81%8D%E5%8E%86%E6%BC%8F%E6%B4%9E.html
- https://www.saury.net/1253.html
- https://www.ddpoc.com/DVB-2024-6870.html
- https://github.com/li8u99/yonyou_exp_plus
- https://github.com/ahisec/nuclei-tps/blob/main/http/vulnerabilities/yonyou/yonyou-fe-templateOfTaohong_manager-traversal.yaml
- https://github.com/MY0723/2022-Hvv-POC/blob/main/%E7%94%A8%E5%8F%8BFE%E5%8D%8F%E4%BD%9C%E5%8A%9E%E5%85%AC%E5%B9%B3%E5%8F%B0templateOfTaohong_manager.jsp%E7%9B%AE%E5%BD%95%E9%81%8D%E5%8E%86.md
- http://bbs.decoyit.com/forum.php?mod=viewthread&tid=218&page=1&mobile=1
- https://cn-sec.com/archives/1878574.html
- https://github.com/novysodope/fupo_for_yonyou
