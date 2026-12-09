---
title: 亿赛通 hiddenWatermark uploadFile任意文件上传漏洞
cve: ''
severity: 中危
type: Code-execution
vendor: ''
product: 亿赛通hiddenWatermark
published: '2024-07-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/qmwl9A802NQkZ-kxh8vMS-1DGPwnr4BySW-47GdLOlrzVN1dOm6J-i8A8fH_rLGB0lD3PxubWHjJF-5WuR6BOz-819lmfWkTiVaT9Yk1TzrLPAz5hzhi
references:
- https://github.com/zan8in/pocwiki/blob/main/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FhiddenWatermark%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://peiqif4ck.github.io/codeaudit/2023/09/articles/2d6e04e436b4b308/
- https://www.cnblogs.com/fuchangjiang/p/17718497.html
- https://www.ihonker.com/thread-32698-1-1.html
- https://github.com/zan8in/pocwiki/blob/main/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3uploadFile%E6%8E%A5%E5%8F%A3%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://blog.luckytain.com/?p=137
- https://zhuanlan.zhihu.com/p/651945065
- https://stack.chaitin.com/vuldb/detail/78e7fc88-914c-4995-b1ff-f5df7718494d
- https://www.sxxdckj.com/cms/a/yi-sai-tong-dian-zi-wen-dang-an-quan-guan-li-xi-tong-cun-zai-wen-jian-shang-chuan-lou-dong-CNVD-2022-91374.html
- https://avd.aliyun.com/detail?id=AVD-2023-1678171
- https://avd.aliyun.com/detail?id=AVD-2024-1706412
- https://www.cnblogs.com/fuchangjiang/p/17718515.html
- https://blog.csdn.net/wpf416533938/article/details/135064956
---

# 亿赛通 hiddenWatermark uploadFile任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/qmwl9A802NQkZ-kxh8vMS-1DGPwnr4BySW-47GdLOlrzVN1dOm6J-i8A8fH_rLGB0lD3PxubWHjJF-5WuR6BOz-819lmfWkTiVaT9Yk1TzrLPAz5hzhi) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Code-execution
- **影响产品**：亿赛通hiddenWatermark
- **收录日期**：2024-07-25
- **PoC 状态**：Not yet public

## 描述

亿赛通中存在任意文件上传漏洞，此漏洞是由于uploadFile接口未充分验证用户输入的数据所导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/zan8in/pocwiki/blob/main/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FhiddenWatermark%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://peiqif4ck.github.io/codeaudit/2023/09/articles/2d6e04e436b4b308/
- https://www.cnblogs.com/fuchangjiang/p/17718497.html
- https://www.ihonker.com/thread-32698-1-1.html
- https://github.com/zan8in/pocwiki/blob/main/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3uploadFile%E6%8E%A5%E5%8F%A3%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://blog.luckytain.com/?p=137
- https://zhuanlan.zhihu.com/p/651945065
- https://stack.chaitin.com/vuldb/detail/78e7fc88-914c-4995-b1ff-f5df7718494d
- https://www.sxxdckj.com/cms/a/yi-sai-tong-dian-zi-wen-dang-an-quan-guan-li-xi-tong-cun-zai-wen-jian-shang-chuan-lou-dong-CNVD-2022-91374.html
- https://avd.aliyun.com/detail?id=AVD-2023-1678171
- https://avd.aliyun.com/detail?id=AVD-2024-1706412
- https://www.cnblogs.com/fuchangjiang/p/17718515.html
- https://blog.csdn.net/wpf416533938/article/details/135064956
