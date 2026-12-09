---
title: 蓝凌OA kmReviewWebserviceService 任意文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: landray
product: 蓝凌EKP
published: '2024-12-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/SxU8j-Uy5erzGIO2GLUnhqcU7TZTb8uLlf38TEMb_N52pyrzqxcRzu32o9zcbbSlGCiiTWe9GET92zcDVow40IbIjPp-cakswPMH59d4yzi6
references:
- https://www.secevery.com/toBugInfo?id=1872249724394586113
- https://github.com/adysec/POC/blob/main/wpoc/%E8%93%9D%E5%87%8COA/%E8%93%9D%E5%87%8CEKP%E7%B3%BB%E7%BB%9F%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E%E9%9B%86%E5%90%88.md
- https://developer.volcengine.com/articles/7381543614968496138
- https://zhuanlan.zhihu.com/p/637421624
- https://www.cnblogs.com/thelostworld/p/14769730.html
- https://blog.csdn.net/qq_36618918/article/details/135507610
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E8%93%9D%E5%87%8COA-custom.jsp-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/596504.html
- https://blog.51cto.com/u_16190539/9913400
- https://zhuanlan.zhihu.com/p/372098643
- https://zeroday.hitcon.org/vulnerability/ZD-2022-00469
- https://qkl.seebug.org/vuldb/ssvid-99542
- https://mrxn.net/jswz/landray-ekp-sys-webservice-sqli.html
- https://www.saury.net/comprehensive/docs/os-poc-docs/page/3
- https://www.cnblogs.com/pandana/p/14779233.html
- https://bbs.chaitin.cn/topic/229
- https://www.sxxdckj.com/cms/a/shen-zhen-shi-lan-ling-ruan-jian-gu-fen-you-xian-gong-si-lan-ling-OA-cun-zai-ren-yi-wen-jian-du-qu-lou-dong.html
- https://blog.csdn.net/LongL_GuYu/article/details/140599529
- https://github.com/tzwlhack/Vulnerability/blob/main/%E8%93%9D%E5%87%8COA%20custom.jsp%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://www.w3xue.com/exp/article/20215/73625.html
---

# 蓝凌OA kmReviewWebserviceService 任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/SxU8j-Uy5erzGIO2GLUnhqcU7TZTb8uLlf38TEMb_N52pyrzqxcRzu32o9zcbbSlGCiiTWe9GET92zcDVow40IbIjPp-cakswPMH59d4yzi6) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：蓝凌EKP
- **收录日期**：2024-12-26
- **PoC 状态**：Not yet public

## 描述

文件读取漏洞是指攻击者通过某种方式获取对系统文件的读取权限，从而访问敏感信息，如配置文件、源代码、用户数据等。这种漏洞通常是由于应用程序未正确实施权限控制或者未对用户输入进行充分过滤和验证导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.secevery.com/toBugInfo?id=1872249724394586113
- https://github.com/adysec/POC/blob/main/wpoc/%E8%93%9D%E5%87%8COA/%E8%93%9D%E5%87%8CEKP%E7%B3%BB%E7%BB%9F%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E%E9%9B%86%E5%90%88.md
- https://developer.volcengine.com/articles/7381543614968496138
- https://zhuanlan.zhihu.com/p/637421624
- https://www.cnblogs.com/thelostworld/p/14769730.html
- https://blog.csdn.net/qq_36618918/article/details/135507610
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E8%93%9D%E5%87%8COA-custom.jsp-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/596504.html
- https://blog.51cto.com/u_16190539/9913400
- https://zhuanlan.zhihu.com/p/372098643
- https://zeroday.hitcon.org/vulnerability/ZD-2022-00469
- https://qkl.seebug.org/vuldb/ssvid-99542
- https://mrxn.net/jswz/landray-ekp-sys-webservice-sqli.html
- https://www.saury.net/comprehensive/docs/os-poc-docs/page/3
- https://www.cnblogs.com/pandana/p/14779233.html
- https://bbs.chaitin.cn/topic/229
- https://www.sxxdckj.com/cms/a/shen-zhen-shi-lan-ling-ruan-jian-gu-fen-you-xian-gong-si-lan-ling-OA-cun-zai-ren-yi-wen-jian-du-qu-lou-dong.html
- https://blog.csdn.net/LongL_GuYu/article/details/140599529
- https://github.com/tzwlhack/Vulnerability/blob/main/%E8%93%9D%E5%87%8COA%20custom.jsp%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://www.w3xue.com/exp/article/20215/73625.html
